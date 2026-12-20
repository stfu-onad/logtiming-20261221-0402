import glob as g
p,=g.glob('/input/*');print(sum(map(int,g.re.findall('took=(\d+)ms',open(p).read()))),file=open(f'/output/{p[7:-2]}out','w'))