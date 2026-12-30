# CST435 Assignment 2

Word count with PySpark on a Spark standalone cluster in Azure.

## Files

- `azure_job.py`: counts the words in `big.txt` and prints the 10 most common, the machines that ran the job, and how long it took.
- `big.txt`: input text (~487MB). It is *The Wealth of Nations* from Project Gutenberg repeated 200 times. Stored with Git LFS.
- `make_big.py`: builds `big.txt` by writing `book.txt` (the Gutenberg text, not included) 200 times.

## Setup

```bash
git lfs install
git clone https://github.com/afiqqo231/cst435-assignment-2.git
```

Copy `big.txt` to `/home/azureuser/cst435/big.txt` on every node. The script reads it from that local path.

## Run

From the master node:

```bash
python azure_job.py <master_ip> <cores>
```

- `master_ip`: IP of the Spark master (port 7077)
- `cores`: max number of cores the job can use

Example:

```bash
python azure_job.py 10.0.0.4 4
```

Output:

```
top 10:  [('the', ...), ...]
computers used:  ['node1', 'node2']
cores: 4, time: 12.34 seconds
```
