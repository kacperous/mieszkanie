set -e
cd "$(dirname "$0")"
rm -rf tour_seq && mkdir tour_seq
i=0
for f in $(ls tour_test/*.png | sort); do
  n=$((10#$(basename "$f" .png)))
  if [ $((n % 2)) -eq 1 ]; then i=$((i+1)); ln -s "../$f" "tour_seq/$(printf %04d $i).png"; fi
done
ffmpeg -y -loglevel error -framerate 12 -i tour_seq/%04d.png -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:scd=fdiff:scd_threshold=8,format=yuv420p" -c:v libx264 -crf 18 -preset slow -movflags +faststart tour_mieszkanie.mp4
ls -la tour_mieszkanie.mp4
