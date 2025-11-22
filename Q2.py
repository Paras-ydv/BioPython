from Bio import SeqIO

fasta_file = "C:/BioPython/sequences.fasta"

for record in SeqIO.parse(fasta_file, "fasta"):
    print("Description:", record.description)
    print("Sequence:", record.seq)
    print("-"*50)

