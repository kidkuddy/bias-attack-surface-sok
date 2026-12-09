# Source this before any phd command in this study.
_BAS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PHD_ENV="$_BAS_ROOT/phd.env"
export EPT_DATA="$_BAS_ROOT/data"
