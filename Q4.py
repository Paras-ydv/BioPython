from Bio.SeqRecord import SeqRecord
from Bio import SeqIO

def convert_fasta_to_genbank(fasta_file, genbank_file):
    records = []
    for record in SeqIO.parse(fasta_file, "fasta"):
        sequence = record.seq
        description = record.description
        id = record.id
        genbank_record = SeqRecord(
            sequence,
            id=id,
            name="Example_Gene",
            description=description,
            annotations={
                "molecule_type": "DNA",
                "gene": "ExampleGene",
                "function": "Hypothetical protein"
            }
        )
        records.append(genbank_record)

    with open(genbank_file, "w") as output_file:
        SeqIO.write(records, output_file, "genbank")
    print(f"All FASTA sequences converted to GenBank format and saved as {genbank_file}")


fasta_file_path = "C:/BioPython/sequences.fasta"
genbank_file_path = "C:/BioPython/converted_sequences.gb"
convert_fasta_to_genbank(fasta_file_path, genbank_file_path) 