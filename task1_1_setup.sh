#!/bin/bash
# Setup for Task 1.1. Run from the top of the homework folder.
# Ryan Lang BIOE Comp Tools

# Setting up log folder first
mkdir -p logs

# Bracket to save output to a log file.
{

echo "Starting task1_1_setup.sh: $(date)"

echo "Creating directories"
mkdir -p data scripts results


# Download the stickleback RNA-seq data using curl

echo "Downloading Stickle_RNAseq.tsv"
curl -o data/Stickle_RNAseq.tsv \
  https://wcresko.github.io/BioE_Comp_Tools_Fa2026/Data_Folder/Stickle_RNAseq.tsv

# Verify download

echo "Verifying download"
ls -lh data/


# First look at the data

echo -e "\n=== First 5 lines (first 8 columns) ==="
head -5 data/Stickle_RNAseq.tsv | cut -f1-8

echo -e "\n=== Line count (should be 81: 80 fish + 1 header) ==="
wc -l data/Stickle_RNAseq.tsv

echo -e "\n=== Column count (should be 604: 4 sample info + 600 genes) ==="
head -1 data/Stickle_RNAseq.tsv | awk -F'\t' '{print NF}'

echo -e "\n=== Fish per genotype/microbiota group (column 4, header skipped) ==="
tail -n +2 data/Stickle_RNAseq.tsv | cut -f4 | sort | uniq -c

echo "Done"

} > logs/task1_1.log 2>&1
