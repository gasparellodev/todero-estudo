#!/bin/zsh
# Gera uma cena pelo Codex: gerar.sh "nome|ref"
cd ~/Projects/loja-familia/arte/lojao
n=${1%%|*}; r=${1#*|}
args=(exec --json --skip-git-repo-check -s read-only -c model_reasoning_effort='"low"')
[[ -n $r ]] && args+=(-i $r)
codex $args - < prompts2/$n.txt > img/$n.jsonl 2> img/$n.err
t=$(head -1 img/$n.jsonl | python3 -c "import sys,json;print(json.loads(sys.stdin.readline()).get('thread_id',''))")
f=$(ls -t ~/.codex/generated_images/$t/*.png 2>/dev/null | head -1)
[[ -n $f ]] && cp $f img/$n.png && ffmpeg -nostdin -loglevel error -y -i img/$n.png -vf scale=1600:-2 -q:v 4 img/$n.jpg && echo "OK $n" || echo "FALHOU $n"
