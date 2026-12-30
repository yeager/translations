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
    done=set()
    if args.output.exists():
        for line in args.output.read_text().splitlines():
            if line.strip():
                r=json.loads(line)
                done.add((r['package'],r['input_sha256'],r['model_revision']))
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
            if key in done:continue
            record=dict(package=key[0],input_sha256=key[1],model_revision=REVISION,
                        advisory_only=True,language_checked=False,second_pass_checked=False)
            try:
                # Oversized descriptions need a separately reviewed, segmented workflow.
                if sum(map(len, source)) > 12000 or len(source) > 32:
                    raise ValueError('oversized source requires segmented review')
                from ddtp_content_scope import requires_scope_review
                if requires_scope_review(source[0], ' '.join(source[1:])):
                    raise ValueError('requires scope review')
                if RISK.search(' '.join(source)):raise ValueError('requires manual review')
                # Keep paragraph boundaries. Split long paragraphs at sentence
                # boundaries before translating, without truncating input.
                chunks=[]; lengths=[]
                for part in source:
                    pieces=re.split(r'(?<=[.!?])\s+(?=[A-ZÅÄÖ])',part) if len(part)>900 else [part]
                    lengths.append(len(pieces));chunks.extend(pieces)
                translated=translate(chunks)
                merged=[];i=0
                for n in lengths:
                    merged.append(' '.join(translated[i:i+n]));i+=n
                record.update(status='draft',candidate_short=merged[0],candidate_paragraphs=merged[1:])
            except ValueError as exc:
                record.update(status='needs_check',reason=str(exc))
            f.write(json.dumps(record,ensure_ascii=False)+'\n');f.flush()
            done.add(key)
            print(row['package'],record['status'],flush=True)

if __name__=='__main__':main()
