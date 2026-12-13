# chain41.sh: fin5 f23 s20 -> backup pkg extras -> cut -> restore -> strips6 + hit sheets hs23
cd /c/Users/TheAMSA/AppData/Local/Temp/claude/89ca071e4e027929/31b07e89-4d45-4c5f-a08d-1da2f48cf8a2/scratchpad/olivier_pkg
source env.sh; WORKER=olivier_pkg
bash scripts/fin5.sh f23 s20 > jobs/fin5_f23.out 2>&1
rm -rf pkg_f22_bak; cp -r pkg pkg_f22_bak
bash scripts/cut.sh f23 s20 > jobs/cut_f23.txt 2>&1
cp -rn pkg_f19_bak/. pkg/; cp -rn pkg_f22_bak/review_fix3 pkg/; cp -rn pkg_f22_bak/crops pkg/
$PY $WW/scripts/hits.py $WW/jobs/t_f23.log $WW/pkg/hits.txt f23 > jobs/hits_f23.txt 2>&1
rm -rf rev/strips6; $PY $WW/scripts/wstrip.py $WW/pkg/clips $WW/rev/strips6 > jobs/strips6.txt 2>&1
$PY $WW/scripts/hitcrops.py $WW/takes/f23.mp4 $WW/jobs/t_f23.log $WW/hc_f23 > jobs/hc_f23.txt 2>&1
mkdir -p pkg/crops/fix5; $PY $WW/scripts/hsheet.py $WW/hc_f23 $WW/pkg/crops/fix5/hs23 >> jobs/hc_f23.txt 2>&1
echo CHAIN_END
