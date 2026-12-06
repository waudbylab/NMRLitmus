#!/usr/bin/env bash
# Publish a built site to a folder of the gh-pages branch, or remove a folder.
#
#   publish.sh SOURCE DEST     copy SOURCE into DEST ("" = the site root)
#   publish.sh --remove DEST   delete DEST (a closed PR or a deleted branch)
#
# Layout of gh-pages:
#   /                        main
#   /pr-preview/pr-N/        pull request N
#   /branch-preview/NAME/    any other branch
#
# gh-pages holds a single commit, rebuilt on every publish, so plots from old
# builds do not accumulate. Each publish changes only its own folder, so
# concurrent runs can retry on top of each other.
set -euo pipefail

if [ "$1" = "--remove" ]; then source=""; dest="$2"; else source="$(realpath "$1")"; dest="$2"; fi
git config user.name "github-actions[bot]"
git config user.email "github-actions[bot]@users.noreply.github.com"

for attempt in 1 2 3 4 5; do
  rm -rf pages && git worktree prune
  if git fetch -q --depth 1 origin gh-pages; then
    old=$(git rev-parse FETCH_HEAD)
    git worktree add -q --detach pages FETCH_HEAD
  else
    old=""
    git worktree add -q --detach pages
    git -C pages rm -rqf --ignore-unmatch .
  fi

  if [ -z "$source" ]; then
    rm -rf "pages/$dest"
  elif [ -z "$dest" ]; then
    # main: replace everything except the previews
    find pages -mindepth 1 -maxdepth 1 ! -name .git ! -name pr-preview ! -name branch-preview -exec rm -rf {} +
    cp -r "$source/." pages/
  else
    rm -rf "pages/$dest" && mkdir -p "pages/$dest"
    cp -r "$source/." "pages/$dest/"
  fi
  touch pages/.nojekyll

  git -C pages add -A
  tree=$(git -C pages write-tree)
  if [ -n "$old" ] && [ "$tree" = "$(git rev-parse "$old^{tree}")" ]; then
    echo "gh-pages unchanged"; exit 0
  fi
  commit=$(git -C pages commit-tree "$tree" -m "Site: ${dest:-main} (${GITHUB_SHA:-local})")
  if git push -q --force-with-lease="gh-pages:$old" origin "$commit:refs/heads/gh-pages"; then
    echo "gh-pages updated: ${dest:-main}"; exit 0
  fi
  echo "gh-pages moved on; retrying ($attempt)"; sleep $((attempt * 3))
done
echo "could not publish to gh-pages" >&2; exit 1
