#!/usr/bin/env python3
"""Produce local Swedish reference drafts. Never submits or approves text."""
import argparse
import fcntl
import hashlib
import json
import os
import time
import re
from pathlib import Path

MODEL='Xenova/opus-mt-en-sv'
REVISION='33d522d806c041cdebecd549c558d22a2b9b4ea4'
# The verb "exploit" also occurs in ordinary CPU scheduling descriptions.
# Exempt only these specific computational phrases. Other risk terms still match.
RISK=re.compile(
    r'\b(?:exploit(?!\s+(?:(?:coarse|fine)-grained\s+parallelism|multiple\s+processors|'
    r'it\s+accordingly\s+and\s+efficiently)\b)|pentest|'
    r'brute.force(?!\s+search\s+of\s+the\s+confidence\s+intervals\s+and\s+correlations\b)|'
    r'malware|credential theft|'
    r'keylogger|vulnerability scanner)\b', re.I)

def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True).encode()).hexdigest()

def retryable_token_failure(record):
    """Retry decoder-limit failures once, after switching to shorter chunks."""
    return bool(record and record.get('status') == 'needs_check' and (
        (record.get('reason') == 'input exceeds 384 tokens' and not record.get('input_token_retry')) or
        (record.get('reason') == 'output reached token limit'
         and not record.get('smaller_chunk_retry'))))

def supported_source(source):
    """Keep long multi-paragraph descriptions intact for segmented review."""
    return bool(source) and len(source) <= 128 and sum(map(len, source)) <= 24000

def retryable_translation_failure(record, source):
    return retryable_token_failure(record) or bool(
        record and record.get('status') == 'needs_check'
        and record.get('reason') == 'oversized source requires segmented review'
        and not record.get('segmented_source_retry') and supported_source(source))

def split_for_tokens(text, count, limit=320):
    """Split without dropping words when a paragraph exceeds the model limit."""
    if count(text) <= limit:
        return [text]
    words = text.split()
    result = []
    while words:
        lo, hi = 1, len(words)
        if count(words[0]) > limit:
            raise ValueError('single token group exceeds model limit')
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if count(' '.join(words[:mid])) <= limit:
                lo = mid
            else:
                hi = mid - 1
        end = lo
        if end < len(words):
            # Prefer a sentence boundary when one is near the token limit.
            for i in range(end, max(1, end * 2 // 3), -1):
                if words[i-1].endswith(('.', '!', '?')):
                    end = i
                    break
        result.append(' '.join(words[:end]))
        words = words[end:]
    return result

def recover_incomplete_tail(path):
    """Preserve a torn final record before resuming an interrupted local journal."""
    if not path.exists():return
    raw=path.read_bytes()
    if not raw or raw.endswith(b'\n'):return
    start=raw.rfind(b'\n')+1
    tail=raw[start:]
    try:
        json.loads(tail)
    except (ValueError,UnicodeDecodeError):
        backup=path.with_name(path.name+f'.partial-{time.time_ns()}')
        backup.write_bytes(tail)
        with path.open('r+b') as f:
            f.truncate(start);f.flush();os.fsync(f.fileno())
    else:
        with path.open('ab') as f:
            f.write(b'\n');f.flush();os.fsync(f.fileno())

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--limit',type=int,default=500)
    ap.add_argument('--batch-size',type=int,default=16)
    ap.add_argument('--retry-token-limits',action='store_true',
                    help='Retry only prior input-token-limit failures with safe splitting')
    args=ap.parse_args()
    if not 1<=args.limit<=500 or not 1<=args.batch_size<=32:ap.error('invalid limit or batch size')
    # Serialize writers for the same journal while allowing different batches
    # to be translated in parallel. Keep the handle alive until main returns.
    journal_lock=args.output.with_name(args.output.name+'.lock').open('a')
    fcntl.flock(journal_lock,fcntl.LOCK_EX)
    import torch
    import onnxruntime as ort
    from transformers import AutoTokenizer
    from optimum.onnxruntime import ORTModelForSeq2SeqLM
    from huggingface_hub import snapshot_download
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    snapshot=snapshot_download(MODEL,revision=REVISION,local_files_only=True)
    tokenizer=AutoTokenizer.from_pretrained(snapshot,local_files_only=True)
    options=ort.SessionOptions()
    options.intra_op_num_threads=4
    options.inter_op_num_threads=1
    model=ORTModelForSeq2SeqLM.from_pretrained(
        snapshot,subfolder='onnx',local_files_only=True,
        provider='CPUExecutionProvider',session_options=options,
        use_cache=True,use_merged=True)
    rows=sorted(json.loads(args.input.read_text()),key=lambda r:r.get('popcon_rank') or 999999)[:args.limit]
    recover_incomplete_tail(args.output)
    latest={}
    if args.output.exists():
        for line in args.output.read_text().splitlines():
            if line.strip():
                r=json.loads(line)
                latest[(r['package'],r['input_sha256'],r['model_revision'])]=r
    # Evaluate source-dependent retries when visiting each input row.
    def translate(parts):
        out=[]
        for i in range(0,len(parts),args.batch_size):
            batch=parts[i:i+args.batch_size]
            inputs=tokenizer(batch,return_tensors='pt',padding=True,truncation=False)
            if inputs.input_ids.shape[1]>384:raise ValueError('input exceeds 384 tokens')
            with torch.inference_mode():
                generated=model.generate(**inputs,max_new_tokens=384,num_beams=2)
            if generated.shape[1]>=385:raise ValueError('output reached token limit')
            out.extend(tokenizer.batch_decode(generated,skip_special_tokens=True))
        return out
    with args.output.open('a',encoding='utf-8') as f:
        for row in rows:
            source=[row['original_short'],*row['original_paragraphs']]
            key=(row['package'],digest(source),REVISION)
            prior = latest.get(key)
            if prior and not (args.retry_token_limits and retryable_translation_failure(prior, source)):
                continue
            record=dict(package=key[0],input_sha256=key[1],model_revision=REVISION,
                        advisory_only=True,language_checked=False,second_pass_checked=False)
            if args.retry_token_limits and latest.get(key, {}).get('reason') == 'output reached token limit':
                record['smaller_chunk_retry'] = True
            if args.retry_token_limits and latest.get(key, {}).get('reason') == 'input exceeds 384 tokens':
                record['input_token_retry'] = True
            if args.retry_token_limits and latest.get(key, {}).get('reason') == 'oversized source requires segmented review':
                record['segmented_source_retry'] = True
            try:
                # Oversized descriptions need a separately reviewed, segmented workflow.
                if not supported_source(source):
                    raise ValueError('oversized source requires segmented review')
                from ddtp_content_scope import requires_scope_review
                if requires_scope_review(source[0], ' '.join(source[1:])):
                    raise ValueError('requires scope review')
                if RISK.search(' '.join(source)):raise ValueError('requires manual review')
                # Keep paragraph boundaries. Split long paragraphs at sentence
                # boundaries before translating, without truncating input.
                chunks=[]; lengths=[]
                # A previous generation can hit the decoder limit even when
                # the source fits. Retry that revision with smaller chunks.
                prior = latest.get(key, {})
                chunk_limit = 120 if (args.retry_token_limits and
                    prior.get('reason') == 'output reached token limit') else 320
                for part in source:
                    pieces=split_for_tokens(part, lambda s: len(tokenizer.encode(
                        s, add_special_tokens=True, truncation=False)), limit=chunk_limit)
                    lengths.append(len(pieces));chunks.extend(pieces)
                translated=translate(chunks)
                merged=[];i=0
                for n in lengths:
                    merged.append(' '.join(translated[i:i+n]));i+=n
                record.update(status='draft',candidate_short=merged[0],candidate_paragraphs=merged[1:])
            except ValueError as exc:
                record.update(status='needs_check',reason=str(exc))
            f.write(json.dumps(record,ensure_ascii=False)+'\n');f.flush()
            print(row['package'],record['status'],flush=True)

if __name__=='__main__':main()
