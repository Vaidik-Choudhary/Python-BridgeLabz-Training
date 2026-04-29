revenue = {
    "BranchA": [1000, 2000, 3000],
    "BranchB": [1500, 2500, 3500],
    "BranchC": [1200, 2200, 3200]
}

max_branch = ""
max_total = 0

for branch, values in revenue.items():
    total = sum(values)
    if total > max_total:
        max_total = total
        max_branch = branch

print("Highest revenue branch:", max_branch)
print("Revenue:", max_total)