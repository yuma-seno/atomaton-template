/^var [A-Za-z0-9_]+_SCHEMA = / { s=$2; inside=1; next }
inside && /^\}\);?$/ { inside=0 }
inside && /^  [^ ].*:/ { k=$0; sub(/^  /,"",k); sub(/:.*/,"",k); print s" "k }
