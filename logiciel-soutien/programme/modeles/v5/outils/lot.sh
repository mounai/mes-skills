# lot.sh N "sous-dossier"… : zip des dossiers de /tmp/w/sortie, coupé en morceaux de 20 Mo dans project-files/soutien/transferts
n=$1; shift; cd /tmp/w/sortie; d=/mnt/project-files/soutien/transferts; python3 - "$d/lot$n.zip" "$@" <<'P'
import zipfile,os,sys
z=zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_STORED)
for r in sys.argv[2:]:
    for a,_,F in sorted(os.walk(r)) if os.path.isdir(r) else [('', [], [r])]:
        for f in sorted(F): z.write(os.path.join(a,f))
z.close()
P
cd $d; split -b 20m -d lot$n.zip lot$n.zip.; ls -la lot$n.zip*; md5sum lot$n.zip
