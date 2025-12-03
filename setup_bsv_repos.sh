#!/bin/bash

# This script clones the bsv-related git repositories
# It takes one argument: the directory where to clone the repos

# Check if the user has provided a directory
if [ -z "$1" ]; then
    echo "Please provide a directory where to clone the repositories."
    echo "Usage: ./setup_bsv_repos.sh <directory>"
    exit 1
fi

# The directory where to clone the repositories
CLONE_DIR=$1

# Create the directory if it doesn't exist
mkdir -p $CLONE_DIR

# The list of repositories to clone
REPOS=(
    "https://github.com/bitcoin-sv/bitcoin-sv-docs.git"
    "https://github.com/bitcoin-sv-specs/brfc-specifications.git"
    "https://github.com/bitcoin-sv/bitcoin-sv.git"
    "https://github.com/BMg-dev/bitcoin-sv-miners-guide.git"
    "https://github.com/bitcoin-sv/merchant-api-docs.git"
)

# Clone each repository
for repo in "${REPOS[@]}"; do
    # Get the repository name from the URL
    repo_name=$(basename $repo .git)
    # Clone the repository into the specified directory
    git clone $repo $CLONE_DIR/$repo_name
done

echo "All repositories cloned successfully in $CLONE_DIR"
