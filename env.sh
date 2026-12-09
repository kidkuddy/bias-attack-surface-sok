# Source this before any phd command in this study.
_BAS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PHD_ENV="$_BAS_ROOT/phd.env"
export EPT_DATA="$_BAS_ROOT/data"
# Optional: an OpenAlex API key raises the daily request limit. Read from the
# macOS keychain when present; never stored in this repository.
if [ -z "${OPENALEX_API_KEY:-}" ] && command -v security >/dev/null 2>&1; then
  _k="$(security find-generic-password -s openalex -a api-key -w 2>/dev/null || true)"
  [ -n "$_k" ] && export OPENALEX_API_KEY="$_k"
  unset _k
fi
