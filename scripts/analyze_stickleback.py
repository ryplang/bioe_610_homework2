#!/usr/bin/env python3
# Task 1.2: Analyze the stickleback RNA-seq data.
# python3 scripts/analyze_stickleback.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read the data
print("Reading", data_file)
df = pd.read_csv(data_file, sep="\t")
print(f"{df.shape[0]} fish, {df.shape[1] - 4} genes")


# Reshape to long format (one row per fish x gene)
long = df.melt(id_vars=["Individual", "Genotype", "Microbiota", "Geno&Micro"],
               var_name="Gene", value_name="Count")


# Mean and variance for all 600 genes
gene_stats = long.groupby("Gene")["Count"].agg(["mean", "var"]).reset_index()
gene_stats.to_csv("results/gene_mean_variance.tsv", sep="\t", index=False)


# Picking the four genes with the highest variance across all 80 fish
candidates = gene_stats[~gene_stats["Gene"].isin(["Gene1", "Gene2", "Gene3", "Gene4"])]
top4 = candidates.sort_values("var", ascending=False)["Gene"].head(4).tolist()
print("Chosen genes:", top4)

four = long[long["Gene"].isin(top4)]


# Summary table: mean, median, sd per genotype x microbiota group
summary = (four.groupby(["Gene", "Genotype", "Microbiota"])["Count"]
               .agg(["mean", "median", "std"]).reset_index())
summary.to_csv("results/four_gene_summary.tsv", sep="\t", index=False)


# Figure 1: violin + points for the four genes
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
for ax, gene in zip(axes.flat, top4):
    d = four[four["Gene"] == gene]
    sns.violinplot(data=d, x="Geno&Micro", y="Count", ax=ax, color="lightgray", inner=None)
    sns.stripplot(data=d, x="Geno&Micro", y="Count", ax=ax, color="black", size=3)
    ax.set_title(gene)
    ax.set_xlabel("Group")
fig.tight_layout()
fig.savefig("results/four_genes_violin.svg")
fig.savefig("results/four_genes_violin.png", dpi=300)


# Figure 2: mean vs variance for all 600 genes (log scales)
fig, ax = plt.subplots(figsize=(6, 6))
ax.scatter(gene_stats["mean"], gene_stats["var"], s=10, alpha=0.6)
lims = [gene_stats["mean"].min(), gene_stats["mean"].max()]
ax.plot(lims, lims, "r--", label="variance = mean")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Mean count")
ax.set_ylabel("Variance")
ax.legend()
fig.tight_layout()
fig.savefig("results/mean_variance.svg")
fig.savefig("results/mean_variance.png", dpi=300)

print("Done. Results written to results/")
