import pathlib,sys
p=pathlib.Path('prepare_omni_index_'+sys.argv[1]+'.py')
s=p.read_text().replace('e=p[int(i)]','e=p[int(i)];t=t.replace(chr(92)+"n",chr(10)) if chr(10) in e.msgid else t')
p.write_text(s)
