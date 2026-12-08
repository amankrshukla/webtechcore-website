#!/usr/bin/env bash
# Synthesizes a royalty-free 30s ambient music bed (no third-party samples,
# so zero licensing risk). Fmaj7 to Am7 pad with a soft pulse at ~100 BPM.
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -y -loglevel error -f lavfi -i "aevalsrc='
  0.06*sin(2*PI*174.61*t)+0.05*sin(2*PI*220*t)+0.05*sin(2*PI*261.63*t)+0.04*sin(2*PI*329.63*t)
  +0.05*sin(2*PI*87.31*t)*(0.6+0.4*sin(2*PI*0.8333*t))
  +0.035*sin(2*PI*523.25*t)*exp(-6*mod(t,0.6))*not(eq(mod(floor(t/0.6),4),3))
  :s=44100:d=30'" \
  -af "lowpass=f=2400,aecho=0.8:0.7:300:0.25,afade=t=in:d=1.2,volume=1.6" \
  -c:a aac -b:a 160k bed.m4a
echo "wrote audio/bed.m4a"
