#!/usr/bin/env bash
set -u
p="$(cd "$(dirname "$0")" && pwd)"; cd "${1:?disposable project}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
cp "$p/supporting/A3M04_stretch_twoProducer.lean" AIEFGateCore/
cp "$p/supporting/A3M04_stretch_twoConsumer.lean" AIEFGateCore/
unshare -rn lake build AIEFGateCore.A3M04_stretch_twoProducer > "$p/evidence_files/M04_stretch_two_producer.log.txt" 2>&1; x=$?; echo "M04 producer=$x"
if [ "$x" = 0 ]; then unshare -rn lake env lean AIEFGateCore/A3M04_stretch_twoConsumer.lean > "$p/evidence_files/M04_stretch_two_consumer.log.txt" 2>&1; echo "M04 consumer=$?"; fi
