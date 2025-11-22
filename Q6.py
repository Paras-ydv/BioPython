# Write a script that uses Entrez to fetch a nucleotide sequence from the NCBI database by using a known accession number, and print out the sequence and the related metadata.

from Bio import Entrez
from Bio import SeqIO

# Step 1: Provide your email for NCBI's Entrez system 
Entrez.email = "parasydv77@example.com"

# Step 2: Specify the accession number of the sequence
accession_number = "NM_001301717" # Example accession number for a human gene

# Step 3: Fetch the sequence from GenBank using Entrez
handle = Entrez.efetch(db="nucleotide", id=accession_number, rettype="gb", retmode="text")

# Step 4: Parse the sequence and metadata 
# Use SeqIO to parse the GenBank format sequence data 
seq_record = SeqIO.read(handle, "genbank")
handle.close()

# Step 5: Print the sequence and metadata 
print(f"Accession Number: {seq_record.id}") 
print(f"Description: {seq_record.description}") 
print(f"Organism: {seq_record.annotations['organism']}") 
print(f"Sequence: {seq_record.seq}")
print(f"Length of Sequence: {len(seq_record.seq)}") 
print(f"Features: {seq_record.features}")
