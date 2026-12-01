"""
Phase 2: GATE 2027 Syllabus Mapping (CORRECTED based on actual question content)
"""

import json, os, re, copy, sys, io
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# ============================================================
# 1. GATE 2027 Syllabus Topic Tree (unchanged)
# ============================================================

syllabus_tree = {
    "General Aptitude": {
        "section_id": "GA",
        "topics": {
            "Verbal Aptitude": {
                "subtopics": [
                    "English grammar",
                    "Vocabulary, idioms, and phrases",
                    "Reading and comprehension",
                    "Narrative sequencing"
                ]
            },
            "Quantitative Aptitude": {
                "subtopics": [
                    "Data interpretation",
                    "Numerical computation and estimation",
                    "Mensuration and geometry",
                    "Elementary statistics and probability"
                ]
            },
            "Analytical Aptitude": {
                "subtopics": [
                    "Logic: deduction and induction",
                    "Analogy",
                    "Numerical relations and reasoning"
                ]
            },
            "Spatial Aptitude": {
                "subtopics": [
                    "Transformation of shapes",
                    "Paper folding, cutting, and patterns"
                ]
            }
        }
    },
    "Engineering Mathematics": {
        "section_id": "BT-S1",
        "topics": {
            "Linear Algebra": {
                "subtopics": [
                    "Matrices and determinants",
                    "Systems of linear equations",
                    "Eigen values and Eigen vectors"
                ]
            },
            "Calculus": {
                "subtopics": [
                    "Limits, continuity, and differentiability",
                    "Partial derivatives, maxima and minima",
                    "Sequences and series",
                    "Gradient, divergence, and curl"
                ]
            },
            "Differential Equations": {
                "subtopics": [
                    "First order ODEs",
                    "Higher order ODEs with constant coefficients",
                    "Cauchy's and Euler's equations",
                    "Laplace transforms"
                ]
            },
            "Probability and Statistics": {
                "subtopics": [
                    "Mean, median, mode and standard deviation",
                    "Probability distributions",
                    "Correlation and regression analysis",
                    "Bayesian Statistics"
                ]
            },
            "Numerical Methods": {
                "subtopics": [
                    "Solution of algebraic equations",
                    "Numerical integration",
                    "Single step method for differential equations"
                ]
            }
        }
    },
    "General Biology": {
        "section_id": "BT-S2",
        "topics": {
            "Biochemistry": {
                "subtopics": [
                    "Biomolecules - structure and function",
                    "Biological membranes",
                    "Metabolism of carbohydrates, lipids, amino acids and nucleic acids",
                    "Photosynthesis, respiration and electron transport chain",
                    "Enzyme kinetics and inhibition"
                ]
            },
            "Microbiology": {
                "subtopics": [
                    "Bacterial classification and diversity",
                    "Bacterial cell structure",
                    "Microbial growth and nutrition",
                    "Operons and gene regulation",
                    "Nitrogen fixation",
                    "Microbial diseases and host-pathogen interactions",
                    "Antibiotics and antimicrobial resistance",
                    "Viruses - structure and classification"
                ]
            },
            "Immunology": {
                "subtopics": [
                    "Lymphoid organs",
                    "Innate immunity and inflammation",
                    "Cytokines and chemokines",
                    "Complement system",
                    "Cellular and humoral immunity",
                    "Antibody diversity and function",
                    "Polyclonal and monoclonal antibodies",
                    "T-cell and B-cell development",
                    "MHC and antigen processing",
                    "Immune tolerance",
                    "Hypersensitivity and autoimmunity",
                    "Immunization and vaccines"
                ]
            }
        }
    },
    "Genetics, Cellular and Molecular Biology": {
        "section_id": "BT-S3",
        "topics": {
            "Genetics and Evolutionary Biology": {
                "subtopics": [
                    "Mendelian inheritance and gene interaction",
                    "Linkage, recombination and chromosome mapping",
                    "Extrachromosomal inheritance",
                    "Microbial genetics",
                    "Horizontal gene transfer and transposable elements",
                    "Chromosomal variation",
                    "Sex determination",
                    "Genetic disorders",
                    "Population genetics",
                    "Epigenetics",
                    "Evolution and speciation"
                ]
            },
            "Cell Biology": {
                "subtopics": [
                    "Eukaryotic cell structure",
                    "Cell cycle and growth control",
                    "Cell signalling and signal transduction",
                    "Post-translational modifications",
                    "Protein trafficking",
                    "Cell death and autophagy",
                    "Extra-cellular matrix"
                ]
            },
            "Molecular Biology": {
                "subtopics": [
                    "Gene and chromosome structure",
                    "Mutations and mutagenesis",
                    "Gene expression regulation",
                    "Replication, transcription, translation",
                    "Non-coding RNA and RNA interference",
                    "DNA damage and repair"
                ]
            }
        }
    },
    "Fundamentals of Biological Engineering": {
        "section_id": "BT-S4",
        "topics": {
            "Bioreaction Engineering": {
                "subtopics": [
                    "Rate law and kinetics",
                    "Ideal reactors",
                    "Enzyme immobilization and diffusion effects",
                    "Cell growth kinetics",
                    "Microbial and enzyme reactors",
                    "Optimization and scale up"
                ]
            },
            "Upstream and Downstream Processing": {
                "subtopics": [
                    "Media formulation and sterilization",
                    "Filtration and centrifugation",
                    "Cell disruption",
                    "Chromatography",
                    "Extraction, adsorption and drying",
                    "Process control and instrumentation"
                ]
            }
        }
    },
    "Plant, Animal and Microbial Biotechnology": {
        "section_id": "BT-S5",
        "topics": {
            "Plant Biotechnology": {
                "subtopics": [
                    "Totipotency and regeneration",
                    "Plant growth regulators",
                    "Tissue culture and cell suspension",
                    "Secondary metabolites and hairy root culture",
                    "Protoplast fusion",
                    "Transgenic plants",
                    "Plastid transformation"
                ]
            },
            "Animal Biotechnology": {
                "subtopics": [
                    "Animal cell culture",
                    "Hybridoma technology",
                    "Stem cell technology",
                    "Transgenic and knockout animals"
                ]
            },
            "Microbial Biotechnology": {
                "subtopics": [
                    "Biomass and metabolite production",
                    "Recombinant protein production",
                    "Industrial and food microbiology",
                    "Screening strategies"
                ]
            }
        }
    },
    "Recombinant DNA Technology and Other Tools": {
        "section_id": "BT-S6",
        "topics": {
            "Recombinant DNA Technology": {
                "subtopics": [
                    "Restriction and modification enzymes",
                    "Vectors",
                    "Gene cloning and recombinant proteins",
                    "Transposons and gene targeting"
                ]
            },
            "Molecular Tools": {
                "subtopics": [
                    "PCR",
                    "DNA/RNA labelling and sequencing",
                    "Blotting techniques",
                    "DNA fingerprinting",
                    "Site-directed mutagenesis",
                    "CRISPR-Cas",
                    "Biosensors",
                    "Protein interaction tools",
                    "Genomics and proteomics"
                ]
            },
            "Analytical Tools": {
                "subtopics": [
                    "Microscopy",
                    "Spectroscopy",
                    "Electrophoresis",
                    "Microarrays",
                    "Immunoassays",
                    "Flow cytometry",
                    "Sequencing techniques"
                ]
            },
            "Computational Tools": {
                "subtopics": [
                    "Bioinformatics resources and databases",
                    "Sequence analysis and alignment",
                    "Structure prediction",
                    "Genomics, proteomics, metabolomics",
                    "Gene prediction and functional annotation",
                    "Metagenomics",
                    "Metabolic engineering and systems biology"
                ]
            }
        }
    }
}

# ============================================================
# 2. Question-to-Topic Mapping (verified against actual question text)
# ============================================================

MAPPING = {}
def m(qid, section, topic, subtopic):
    MAPPING[qid] = (section, topic, subtopic)

# ===========================================================
# GATE 2023 (65 questions: Q01-Q10 GA, Q11-Q65 BT)
# ===========================================================
# --- GA Q01-Q10 ---
m("GATE-2023-BT-Q01", "General Aptitude", "Verbal Aptitude", "English grammar")               # fill blank: your
m("GATE-2023-BT-Q02", "General Aptitude", "Verbal Aptitude", "Vocabulary, idioms, and phrases") # analogy: cite
m("GATE-2023-BT-Q03", "General Aptitude", "Quantitative Aptitude", "Mensuration and geometry")  # parallelogram RS length
m("GATE-2023-BT-Q04", "General Aptitude", "Analytical Aptitude", "Logic: deduction and induction") # Fields medal inference
m("GATE-2023-BT-Q05", "General Aptitude", "Spatial Aptitude", "Transformation of shapes")       # symmetry line, colouring squares
m("GATE-2023-BT-Q06", "General Aptitude", "Analytical Aptitude", "Logic: deduction and induction") # cruel creatures logic
m("GATE-2023-BT-Q07", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation") # sand/cement ratio cost
m("GATE-2023-BT-Q08", "General Aptitude", "Verbal Aptitude", "Reading and comprehension")       # World Bank passage
m("GATE-2023-BT-Q09", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation") # coefficient of x^4
m("GATE-2023-BT-Q10", "General Aptitude", "Spatial Aptitude", "Transformation of shapes")       # tiling plane with rhombus

# --- BT Q11-Q35 (1-mark) ---
m("GATE-2023-BT-Q11", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # eukaryotic transcription by DNA-dep RNA pol
m("GATE-2023-BT-Q12", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Cell signalling and signal transduction")  # acetylcholine GPCR heart pacemaker
m("GATE-2023-BT-Q13", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Gene expression regulation")  # alternative splicing assertion-reason
m("GATE-2023-BT-Q14", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Chromosomal variation")  # chromosome mutations
m("GATE-2023-BT-Q15", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Gene and chromosome structure")  # C-value paradox
m("GATE-2023-BT-Q16", "General Biology", "Immunology", "Cellular and humoral immunity")  # immune checkpoint inhibitors
m("GATE-2023-BT-Q17", "General Biology", "Immunology", "MHC and antigen processing")  # cross-presentation dendritic cells
m("GATE-2023-BT-Q18", "General Biology", "Immunology", "T-cell and B-cell development")  # B-cell development bone marrow
m("GATE-2023-BT-Q19", "General Biology", "Microbiology", "Nitrogen fixation")  # leghemoglobin protects nitrogenase
m("GATE-2023-BT-Q20", "General Biology", "Microbiology", "Viruses - structure and classification")  # bacteriophage infection sequence
m("GATE-2023-BT-Q21", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Post-translational modifications")  # ubiquitin proteasome
m("GATE-2023-BT-Q22", "Recombinant DNA Technology and Other Tools", "Analytical Tools", "Immunoassays")  # ELISA enzymes
m("GATE-2023-BT-Q23", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Hybridoma technology")  # HGPRT myeloma
m("GATE-2023-BT-Q24", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "Blotting techniques")  # Southern/Northern
m("GATE-2023-BT-Q25", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Non-coding RNA and RNA interference")  # types of RNA functions
m("GATE-2023-BT-Q26", "Recombinant DNA Technology and Other Tools", "Computational Tools", "Sequence analysis and alignment")  # PSI-BLAST remote homologs
m("GATE-2023-BT-Q27", "Recombinant DNA Technology and Other Tools", "Computational Tools", "Sequence analysis and alignment")  # Needleman-Wunsch global alignment
m("GATE-2023-BT-Q28", "Recombinant DNA Technology and Other Tools", "Analytical Tools", "Spectroscopy")  # CD, FTIR, MS, XRD for 2° structure
m("GATE-2023-BT-Q29", "Plant, Animal and Microbial Biotechnology", "Plant Biotechnology", "Plant growth regulators")  # auxin adventitious root
m("GATE-2023-BT-Q30", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Mendelian inheritance and gene interaction")  # X-linked Fabry disease
m("GATE-2023-BT-Q31", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # limit cos2x-cos4x/x^2
m("GATE-2023-BT-Q32", "Engineering Mathematics", "Calculus", "Sequences and series")  # sum 1+3+5+... first 50 terms
m("GATE-2023-BT-Q33", "Engineering Mathematics", "Probability and Statistics", "Probability distributions")  # dice product=12
m("GATE-2023-BT-Q34", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # 7^(3x)=216, find 7^(-x)
m("GATE-2023-BT-Q35", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # intersection distance

# --- BT Q36-Q65 (2-mark) ---
m("GATE-2023-BT-Q36", "General Biology", "Immunology", "Immune tolerance")  # anergy, AICD, receptor editing, Tregs
m("GATE-2023-BT-Q37", "General Biology", "Microbiology", "Bacterial classification and diversity")  # halophile, piezophile, mesophile, xerophile
m("GATE-2023-BT-Q38", "General Biology", "Microbiology", "Viruses - structure and classification")  # T4, SARS-CoV-2, φ6, φX174 genomes
m("GATE-2023-BT-Q39", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Epigenetics")  # tumor suppressor inactivation
m("GATE-2023-BT-Q40", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # amino acid catabolism
m("GATE-2023-BT-Q41", "Recombinant DNA Technology and Other Tools", "Recombinant DNA Technology", "Vectors")  # cloning vectors
m("GATE-2023-BT-Q42", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "CRISPR-Cas")
m("GATE-2023-BT-Q43", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Linkage, recombination and chromosome mapping")
m("GATE-2023-BT-Q44", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Cell cycle and growth control")
m("GATE-2023-BT-Q45", "General Biology", "Immunology", "Antibody diversity and function")  # Ig class switching
m("GATE-2023-BT-Q46", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")
m("GATE-2023-BT-Q47", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")
m("GATE-2023-BT-Q48", "Plant, Animal and Microbial Biotechnology", "Plant Biotechnology", "Transgenic plants")
m("GATE-2023-BT-Q49", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # amino acid structure
m("GATE-2023-BT-Q50", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "PCR")  # RT-PCR
m("GATE-2023-BT-Q51", "General Biology", "Microbiology", "Operons and gene regulation")  # lac operon
m("GATE-2023-BT-Q52", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")
m("GATE-2023-BT-Q53", "General Biology", "Biochemistry", "Biological membranes")  # membrane transport
m("GATE-2023-BT-Q54", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Chromatography")
m("GATE-2023-BT-Q55", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")
m("GATE-2023-BT-Q56", "Plant, Animal and Microbial Biotechnology", "Microbial Biotechnology", "Biomass and metabolite production")
m("GATE-2023-BT-Q57", "Engineering Mathematics", "Linear Algebra", "Matrices and determinants")
m("GATE-2023-BT-Q58", "Engineering Mathematics", "Differential Equations", "First order ODEs")
m("GATE-2023-BT-Q59", "General Biology", "Immunology", "Innate immunity and inflammation")
m("GATE-2023-BT-Q60", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Population genetics")
m("GATE-2023-BT-Q61", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Ideal reactors")
m("GATE-2023-BT-Q62", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Filtration and centrifugation")
m("GATE-2023-BT-Q63", "Recombinant DNA Technology and Other Tools", "Computational Tools", "Structure prediction")
m("GATE-2023-BT-Q64", "Engineering Mathematics", "Probability and Statistics", "Mean, median, mode and standard deviation")
m("GATE-2023-BT-Q65", "Engineering Mathematics", "Numerical Methods", "Numerical integration")

# ===========================================================
# GATE 2024 (verified against actual question text)
# ===========================================================
# --- GA Q01-Q10 ---
m("GATE-2024-BT-Q01", "General Aptitude", "Verbal Aptitude", "English grammar")
m("GATE-2024-BT-Q02", "General Aptitude", "Verbal Aptitude", "Vocabulary, idioms, and phrases")
m("GATE-2024-BT-Q03", "General Aptitude", "Quantitative Aptitude", "Data interpretation")
m("GATE-2024-BT-Q04", "General Aptitude", "Analytical Aptitude", "Logic: deduction and induction")
m("GATE-2024-BT-Q05", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation")
m("GATE-2024-BT-Q06", "General Aptitude", "Verbal Aptitude", "Reading and comprehension")
m("GATE-2024-BT-Q07", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation")
m("GATE-2024-BT-Q08", "General Aptitude", "Quantitative Aptitude", "Data interpretation")
m("GATE-2024-BT-Q09", "General Aptitude", "Analytical Aptitude", "Logic: deduction and induction")
m("GATE-2024-BT-Q10", "General Aptitude", "Spatial Aptitude", "Transformation of shapes")

# --- BT Q11-Q35 (1-mark) --- CORRECTED based on actual content
m("GATE-2024-BT-Q11", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Chromatography")  # adsorption chromatography silica
m("GATE-2024-BT-Q12", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # transfer function first-order
m("GATE-2024-BT-Q13", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # thermodynamics context → biochem thermodynamics
m("GATE-2024-BT-Q14", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Microbial and enzyme reactors")  # Reynolds number stirred tank
m("GATE-2024-BT-Q15", "General Biology", "Microbiology", "Microbial growth and nutrition")  # mutualism nutrient exchange
m("GATE-2024-BT-Q16", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Mendelian inheritance and gene interaction")  # Mendel's law of segregation
m("GATE-2024-BT-Q17", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Protein trafficking")  # co-translational translocation ER
m("GATE-2024-BT-Q18", "General Biology", "Immunology", "Antibody diversity and function")  # 2-mercaptoethanol disulfide Ig
m("GATE-2024-BT-Q19", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Cell death and autophagy")  # apoptosis inter-digital space
m("GATE-2024-BT-Q20", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Transgenic and knockout animals")  # nuclear transfer cloning goat
m("GATE-2024-BT-Q21", "General Biology", "Microbiology", "Viruses - structure and classification")  # φX174 ssDNA bacteriophage
m("GATE-2024-BT-Q22", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Animal cell culture")  # insect cell line Sf9
m("GATE-2024-BT-Q23", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "DNA/RNA labelling and sequencing")  # Sanger sequencing
m("GATE-2024-BT-Q24", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # nucleotide vs nucleoside → phosphorus
m("GATE-2024-BT-Q25", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # TCA cycle amphibolic
m("GATE-2024-BT-Q26", "General Biology", "Immunology", "Antibody diversity and function")  # denatured protein antibody recognizes primary
m("GATE-2024-BT-Q27", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Gene and chromosome structure")  # pseudogenes don't code for protein
m("GATE-2024-BT-Q28", "Engineering Mathematics", "Linear Algebra", "Systems of linear equations")  # non-zero solution linear system
m("GATE-2024-BT-Q29", "Engineering Mathematics", "Calculus", "Sequences and series")  # series 1+sinx+cos^2x+...
m("GATE-2024-BT-Q30", "Engineering Mathematics", "Differential Equations", "First order ODEs")  # dy/dx=y+e^(-x)
m("GATE-2024-BT-Q31", "Engineering Mathematics", "Probability and Statistics", "Probability distributions")  # die probability
m("GATE-2024-BT-Q32", "Engineering Mathematics", "Calculus", "Gradient, divergence, and curl")  # vector cross product perpendicular
m("GATE-2024-BT-Q33", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")  # degree of reduction oxalic acid
m("GATE-2024-BT-Q34", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # E. coli doubling time
m("GATE-2024-BT-Q35", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Media formulation and sterilization")  # decimal reduction time sterilization

# --- BT Q36-Q65 (2-mark) --- CORRECTED
m("GATE-2024-BT-Q36", "General Biology", "Microbiology", "Microbial diseases and host-pathogen interactions")  # disease-vector matching (Chagas, Trypanosomiasis)
m("GATE-2024-BT-Q37", "Plant, Animal and Microbial Biotechnology", "Microbial Biotechnology", "Industrial and food microbiology")  # industrial enzymes (lipase, amylase)
m("GATE-2024-BT-Q38", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # primase, helicase, RNA-dep RNA synth
m("GATE-2024-BT-Q39", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Animal cell culture")  # glutamine, trypsin, FBS in cell culture
m("GATE-2024-BT-Q40", "Recombinant DNA Technology and Other Tools", "Recombinant DNA Technology", "Gene cloning and recombinant proteins")  # DEPC, EDTA, EtBr in molecular bio
m("GATE-2024-BT-Q41", "Recombinant DNA Technology and Other Tools", "Analytical Tools", "Spectroscopy")  # blue laser flow cyt, tungsten TEM, NMR → analytical techniques
m("GATE-2024-BT-Q42", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Genetic disorders")  # sickle cell, cystic fibrosis, Huntington
m("GATE-2024-BT-Q43", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Evolution and speciation")  # convergent evolution wings
m("GATE-2024-BT-Q44", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # uncompetitive inhibitor
m("GATE-2024-BT-Q45", "Plant, Animal and Microbial Biotechnology", "Plant Biotechnology", "Secondary metabolites and hairy root culture")  # alkaloids secondary metabolites
m("GATE-2024-BT-Q46", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "DNA fingerprinting")  # RFLP allele detection
m("GATE-2024-BT-Q47", "Plant, Animal and Microbial Biotechnology", "Plant Biotechnology", "Tissue culture and cell suspension")  # biotic elicitors plant cell culture
m("GATE-2024-BT-Q48", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Cell cycle and growth control")  # mammalian cell fails to undergo mitosis
m("GATE-2024-BT-Q49", "Plant, Animal and Microbial Biotechnology", "Plant Biotechnology", "Plant growth regulators")  # synthetic auxins
m("GATE-2024-BT-Q50", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # mRNA sequence analysis translation
m("GATE-2024-BT-Q51", "General Biology", "Microbiology", "Operons and gene regulation")  # lac operon β-galactosidase
m("GATE-2024-BT-Q52", "General Biology", "Microbiology", "Microbial growth and nutrition")  # factors affecting microbial growth batch
m("GATE-2024-BT-Q53", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Ideal reactors")  # chemostat cell washout
m("GATE-2024-BT-Q54", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # heat exchanger counter-current
m("GATE-2024-BT-Q55", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # Aspergillus citric acid batch, OUR
m("GATE-2024-BT-Q56", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Optimization and scale up")  # scale-up ethanol bioreactor impeller
m("GATE-2024-BT-Q57", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # ATP hydrolysis free energy coupled reaction
m("GATE-2024-BT-Q58", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # E. coli growth curve phases
m("GATE-2024-BT-Q59", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Ideal reactors")  # fermentor fill rate leak differential
m("GATE-2024-BT-Q60", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # fed-batch quasi-steady state
m("GATE-2024-BT-Q61", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Optimization and scale up")  # scale-up 20L to 20000L fungal fermentation
m("GATE-2024-BT-Q62", "Engineering Mathematics", "Linear Algebra", "Eigen values and Eigen vectors")  # eigenvector eigenvalue matrix
m("GATE-2024-BT-Q63", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # limit x/2 ln(1+2024/x)
m("GATE-2024-BT-Q64", "Engineering Mathematics", "Differential Equations", "Cauchy's and Euler's equations")  # x^2 y'' + 4y = alpha x y' Euler equation
m("GATE-2024-BT-Q65", "Engineering Mathematics", "Numerical Methods", "Numerical integration")  # trapezoidal rule integral x^2

# ===========================================================
# GATE 2025 (verified against actual question text)
# ===========================================================
# --- GA Q01-Q10 ---
m("GATE-2025-BT-Q01", "General Aptitude", "Verbal Aptitude", "English grammar")
m("GATE-2025-BT-Q02", "General Aptitude", "Verbal Aptitude", "Vocabulary, idioms, and phrases")
m("GATE-2025-BT-Q03", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation")
m("GATE-2025-BT-Q04", "General Aptitude", "Analytical Aptitude", "Numerical relations and reasoning")
m("GATE-2025-BT-Q05", "General Aptitude", "Spatial Aptitude", "Paper folding, cutting, and patterns")
m("GATE-2025-BT-Q06", "General Aptitude", "Verbal Aptitude", "Reading and comprehension")
m("GATE-2025-BT-Q07", "General Aptitude", "Quantitative Aptitude", "Data interpretation")
m("GATE-2025-BT-Q08", "General Aptitude", "Analytical Aptitude", "Logic: deduction and induction")
m("GATE-2025-BT-Q09", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation")
m("GATE-2025-BT-Q10", "General Aptitude", "Spatial Aptitude", "Transformation of shapes")

# --- BT Q11-Q35 (1-mark) --- CORRECTED
m("GATE-2025-BT-Q11", "General Biology", "Microbiology", "Microbial diseases and host-pathogen interactions")  # Koch's postulate → disease
m("GATE-2025-BT-Q12", "General Biology", "Microbiology", "Viruses - structure and classification")  # C. diphtheriae + bacteriophage (lysogenic conversion)
m("GATE-2025-BT-Q13", "Engineering Mathematics", "Differential Equations", "First order ODEs")  # dy/dt = λ(y+2) bacterial growth → math ODE
m("GATE-2025-BT-Q14", "Engineering Mathematics", "Calculus", "Partial derivatives, maxima and minima")  # min of f(x)=x+4/x for x>0
m("GATE-2025-BT-Q15", "General Biology", "Immunology", "T-cell and B-cell development")  # T-cell receptor diversity
m("GATE-2025-BT-Q16", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Non-coding RNA and RNA interference")  # piRNAs
m("GATE-2025-BT-Q17", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # alanine racemase coenzyme PLP
m("GATE-2025-BT-Q18", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # monosaccharide epimers
m("GATE-2025-BT-Q19", "Plant, Animal and Microbial Biotechnology", "Microbial Biotechnology", "Biomass and metabolite production")  # biofuel, bioplastic, industrial enzymes matching
m("GATE-2025-BT-Q20", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Animal cell culture")  # CHO cells glycosylated recombinant protein
m("GATE-2025-BT-Q21", "General Biology", "Microbiology", "Bacterial classification and diversity")  # distinguish Archaea from Bacteria
m("GATE-2025-BT-Q22", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Non-coding RNA and RNA interference")  # miRNA biogenesis Drosha Dicer
m("GATE-2025-BT-Q23", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Filtration and centrifugation")  # separation by molecular size
m("GATE-2025-BT-Q24", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # optical activity amino acids
m("GATE-2025-BT-Q25", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Microbial and enzyme reactors")  # non-Newtonian fluid behavior
m("GATE-2025-BT-Q26", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")  # degree of reduction per C-mole
m("GATE-2025-BT-Q27", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Chromatography")  # downstream processing recombinant protein
m("GATE-2025-BT-Q28", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # doubling time → specific growth rate
m("GATE-2025-BT-Q29", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # isobaric process ideal gas → thermodynamics in biochem context
m("GATE-2025-BT-Q30", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Mendelian inheritance and gene interaction")  # albinism recessive probability
m("GATE-2025-BT-Q31", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Gene and chromosome structure")  # B-DNA contour length calculation
m("GATE-2025-BT-Q32", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # Michaelis-Menten v0/Vmax when [S]=20Km
m("GATE-2025-BT-Q33", "Engineering Mathematics", "Numerical Methods", "Solution of algebraic equations")  # Newton-Raphson e^x-2=0
m("GATE-2025-BT-Q34", "Engineering Mathematics", "Linear Algebra", "Systems of linear equations")  # 2x+3y=6 and 4x+6y=3k consistent
m("GATE-2025-BT-Q35", "Engineering Mathematics", "Probability and Statistics", "Probability distributions")  # two dice sum=7

# --- BT Q36-Q65 (2-mark) --- CORRECTED
m("GATE-2025-BT-Q36", "General Biology", "Microbiology", "Microbial growth and nutrition")  # photolithotroph etc nutrition matching
m("GATE-2025-BT-Q37", "General Biology", "Biochemistry", "Photosynthesis, respiration and electron transport chain")  # FCCP, cyanide, rotenone, oligomycin - mitochondrial inhibitors
m("GATE-2025-BT-Q38", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # octapeptide amino acid analysis
m("GATE-2025-BT-Q39", "General Biology", "Immunology", "Hypersensitivity and autoimmunity")  # Type I-IV hypersensitivity matching
m("GATE-2025-BT-Q40", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "DNA damage and repair")  # gyrase, glycosylase → DNA repair enzymes
m("GATE-2025-BT-Q41", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # coenzyme-reaction type (TPP, CoA, NAD, biotin)
m("GATE-2025-BT-Q42", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # first-order response thermometer 95%
m("GATE-2025-BT-Q43", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # first-order process ODE PI control
m("GATE-2025-BT-Q44", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Microbial and enzyme reactors")  # Rushton turbine power requirement
m("GATE-2025-BT-Q45", "Engineering Mathematics", "Differential Equations", "Higher order ODEs with constant coefficients")  # d2y/dt2 + m dy/dt + ny = 0
m("GATE-2025-BT-Q46", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # differentiable at x=0 piecewise
m("GATE-2025-BT-Q47", "Recombinant DNA Technology and Other Tools", "Computational Tools", "Bioinformatics resources and databases")  # BLAST, PDB, KEGG, UniProt matching
m("GATE-2025-BT-Q48", "Plant, Animal and Microbial Biotechnology", "Plant Biotechnology", "Transgenic plants")  # herbicide resistance in plants
m("GATE-2025-BT-Q49", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # glycolysis intermediates erythrocytes
m("GATE-2025-BT-Q50", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # DNA replication initiation eukaryotes
m("GATE-2025-BT-Q51", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Eukaryotic cell structure")  # intraflagellar transport proteins
m("GATE-2025-BT-Q52", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # telomerase function
m("GATE-2025-BT-Q53", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Mendelian inheritance and gene interaction")  # blood group genetics A+ x AB+
m("GATE-2025-BT-Q54", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Enzyme immobilization and diffusion effects")  # effectiveness factor mass-transfer limited
m("GATE-2025-BT-Q55", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "Genomics and proteomics")  # histone modification detection methods
m("GATE-2025-BT-Q56", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # amino acids with two chiral carbons
m("GATE-2025-BT-Q57", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Extraction, adsorption and drying")  # Raoult's law benzene-toluene VLE
m("GATE-2025-BT-Q58", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # biomass yield from glucose
m("GATE-2025-BT-Q59", "Engineering Mathematics", "Calculus", "Sequences and series")  # recursive sequence a_n = (1+a_{n-1})/2
m("GATE-2025-BT-Q60", "Recombinant DNA Technology and Other Tools", "Analytical Tools", "Spectroscopy")  # absorbance 2 → % light transmitted
m("GATE-2025-BT-Q61", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # heat exchanger cooling medium
m("GATE-2025-BT-Q62", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Ideal reactors")  # chemostat Monod dilution rate
m("GATE-2025-BT-Q63", "Engineering Mathematics", "Linear Algebra", "Eigen values and Eigen vectors")  # eigenvalues of matrix A
m("GATE-2025-BT-Q64", "Recombinant DNA Technology and Other Tools", "Analytical Tools", "Spectroscopy")  # NMR spectrometer Tesla calculation
m("GATE-2025-BT-Q65", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # coupled reactions G6P ATP free energy

# ===========================================================
# GATE 2026 (verified against actual question text)
# ===========================================================
# --- GA Q01-Q10 ---
m("GATE-2026-BT-Q01", "General Aptitude", "Verbal Aptitude", "English grammar")
m("GATE-2026-BT-Q02", "General Aptitude", "Verbal Aptitude", "Vocabulary, idioms, and phrases")
m("GATE-2026-BT-Q03", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation")
m("GATE-2026-BT-Q04", "General Aptitude", "Analytical Aptitude", "Logic: deduction and induction")
m("GATE-2026-BT-Q05", "General Aptitude", "Quantitative Aptitude", "Data interpretation")
m("GATE-2026-BT-Q06", "General Aptitude", "Verbal Aptitude", "Reading and comprehension")
m("GATE-2026-BT-Q07", "General Aptitude", "Spatial Aptitude", "Paper folding, cutting, and patterns")
m("GATE-2026-BT-Q08", "General Aptitude", "Analytical Aptitude", "Numerical relations and reasoning")
m("GATE-2026-BT-Q09", "General Aptitude", "Quantitative Aptitude", "Numerical computation and estimation")
m("GATE-2026-BT-Q10", "General Aptitude", "Spatial Aptitude", "Transformation of shapes")

# --- BT Q11-Q35 (1-mark) --- CORRECTED based on actual content
m("GATE-2026-BT-Q11", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # f1(x)+f2(x) limit as x→2
m("GATE-2026-BT-Q12", "Engineering Mathematics", "Linear Algebra", "Eigen values and Eigen vectors")  # eigenvalue of 2x2 matrix
m("GATE-2026-BT-Q13", "Engineering Mathematics", "Calculus", "Partial derivatives, maxima and minima")  # highest area under curve x=0 to 10
m("GATE-2026-BT-Q14", "Recombinant DNA Technology and Other Tools", "Analytical Tools", "Flow cytometry")  # TP53 heterogeneity → flow cytometry
m("GATE-2026-BT-Q15", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # PI controller transfer function
m("GATE-2026-BT-Q16", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # enzyme protection from ROS (superoxide dismutase/catalase)
m("GATE-2026-BT-Q17", "General Biology", "Microbiology", "Nitrogen fixation")  # nitrogen fixation electron flow
m("GATE-2026-BT-Q18", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Hybridoma technology")  # hypoxanthine in monoclonal Ab production
m("GATE-2026-BT-Q19", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Chromatography")  # gel filtration elution order
m("GATE-2026-BT-Q20", "General Biology", "Microbiology", "Antibiotics and antimicrobial resistance")  # antibiotic blocks peptidyl transferase (chloramphenicol)
m("GATE-2026-BT-Q21", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # catalytic efficiency kcat/Km
m("GATE-2026-BT-Q22", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # RNA primer removal bacterial DNA replication
m("GATE-2026-BT-Q23", "General Biology", "Biochemistry", "Biomolecules - structure and function")  # carbohydrate glycosidic linkages
m("GATE-2026-BT-Q24", "Plant, Animal and Microbial Biotechnology", "Microbial Biotechnology", "Biomass and metabolite production")  # anaerobic biogas production steps
m("GATE-2026-BT-Q25", "General Biology", "Biochemistry", "Photosynthesis, respiration and electron transport chain")  # light reactions products
m("GATE-2026-BT-Q26", "Recombinant DNA Technology and Other Tools", "Molecular Tools", "CRISPR-Cas")  # CRISPR/Cas9 sgRNA not natural
m("GATE-2026-BT-Q27", "Engineering Mathematics", "Differential Equations", "Higher order ODEs with constant coefficients")  # d2y/dx2 - y = 0 → e^(Ax)
m("GATE-2026-BT-Q28", "General Biology", "Biochemistry", "Metabolism of carbohydrates, lipids, amino acids and nucleic acids")  # ATP-ADP translocase inhibitor
m("GATE-2026-BT-Q29", "Genetics, Cellular and Molecular Biology", "Cell Biology", "Extra-cellular matrix")  # ECM proteins
m("GATE-2026-BT-Q30", "Recombinant DNA Technology and Other Tools", "Computational Tools", "Sequence analysis and alignment")  # BLAST databases
m("GATE-2026-BT-Q31", "Engineering Mathematics", "Probability and Statistics", "Mean, median, mode and standard deviation")  # mean of 0.01 to 1 series
m("GATE-2026-BT-Q32", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # Vmax, Km → kcat calculation
m("GATE-2026-BT-Q33", "General Biology", "Microbiology", "Microbial growth and nutrition")  # viable cell count dilution plating
m("GATE-2026-BT-Q34", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")  # Gibbs free energy electron equivalent
m("GATE-2026-BT-Q35", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # specific activity purified enzyme

# --- BT Q36-Q65 (2-mark) --- CORRECTED
m("GATE-2026-BT-Q36", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Process control and instrumentation")  # open-loop transfer function Laplace
m("GATE-2026-BT-Q37", "General Biology", "Immunology", "Antibody diversity and function")  # J gene, Treg, TCR, C region immunology
m("GATE-2026-BT-Q38", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Genetic disorders")  # Klinefelter, Down, Turner, CML
m("GATE-2026-BT-Q39", "General Biology", "Biochemistry", "Biological membranes")  # lectins, ABC transporters, cell biology/membrane
m("GATE-2026-BT-Q40", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # elemental analysis biomass formula
m("GATE-2026-BT-Q41", "Engineering Mathematics", "Linear Algebra", "Matrices and determinants")  # 3x3 matrix properties
m("GATE-2026-BT-Q42", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # AGA stop codon in mitochondria
m("GATE-2026-BT-Q43", "Genetics, Cellular and Molecular Biology", "Molecular Biology", "Replication, transcription, translation")  # mRNA C-terminal protein size calculation
m("GATE-2026-BT-Q44", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Microbial and enzyme reactors")  # dissolved oxygen probe KLa determination
m("GATE-2026-BT-Q45", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")  # Newtonian fluid shear stress vs rate
m("GATE-2026-BT-Q46", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Microbial and enzyme reactors")  # volumetric mass transfer coefficient increase
m("GATE-2026-BT-Q47", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Microbial and enzyme reactors")  # laminar-turbulent transition pipe flow
m("GATE-2026-BT-Q48", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Epigenetics")  # posttranslational modifications epigenetic
m("GATE-2026-BT-Q49", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Ideal reactors")  # ideal PFR properties
m("GATE-2026-BT-Q50", "General Biology", "Biochemistry", "Enzyme kinetics and inhibition")  # ΔG enzyme reaction thermodynamics
m("GATE-2026-BT-Q51", "Engineering Mathematics", "Numerical Methods", "Numerical integration")  # trapezoidal method dy/dx=1/x
m("GATE-2026-BT-Q52", "Engineering Mathematics", "Linear Algebra", "Systems of linear equations")  # parallel lines value of a
m("GATE-2026-BT-Q53", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # chord length circle intersection
m("GATE-2026-BT-Q54", "Engineering Mathematics", "Differential Equations", "First order ODEs")  # heat exchanger cooling Newton's law
m("GATE-2026-BT-Q55", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # Monod model washout dilution rate
m("GATE-2026-BT-Q56", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Ideal reactors")  # CSTR cell recycle
m("GATE-2026-BT-Q57", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")  # electron equivalent acetate
m("GATE-2026-BT-Q58", "Engineering Mathematics", "Calculus", "Limits, continuity, and differentiability")  # dy/dx plot → find y(3) graphical integration
m("GATE-2026-BT-Q59", "Fundamentals of Biological Engineering", "Upstream and Downstream Processing", "Media formulation and sterilization")  # batch sterilizer thermal deactivation
m("GATE-2026-BT-Q60", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Rate law and kinetics")  # zero order reaction time
m("GATE-2026-BT-Q61", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # Monod chemostat steady state
m("GATE-2026-BT-Q62", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Cell growth kinetics")  # phosphorus requirement for microbial cells
m("GATE-2026-BT-Q63", "Plant, Animal and Microbial Biotechnology", "Animal Biotechnology", "Animal cell culture")  # clonal mammalian cell line doubling
m("GATE-2026-BT-Q64", "Genetics, Cellular and Molecular Biology", "Genetics and Evolutionary Biology", "Mendelian inheritance and gene interaction")  # X-linked recessive inheritance
m("GATE-2026-BT-Q65", "Fundamentals of Biological Engineering", "Bioreaction Engineering", "Enzyme immobilization and diffusion effects")  # packed bed bioreactor Damkoehler number

# ============================================================
# 3. Apply mapping and generate outputs
# ============================================================

def main():
    with open(DATA / "questions_raw.json", "r", encoding="utf-8") as f:
        questions = json.load(f)

    print(f"Loaded {len(questions)} questions from questions_raw.json")

    q_ids = {q["id"] for q in questions}
    mapped_ids = set(MAPPING.keys())

    missing = q_ids - mapped_ids
    extra = mapped_ids - q_ids

    if missing:
        print(f"WARNING: {len(missing)} questions without mapping: {sorted(missing)[:10]}...")
    if extra:
        print(f"WARNING: {len(extra)} mapping entries without questions: {sorted(extra)[:10]}...")

    errors = []
    for qid, (sec, top, sub) in MAPPING.items():
        if sec == "EXCLUDED":
            continue
        if sec not in syllabus_tree:
            errors.append(f"{qid}: section '{sec}' not in tree")
            continue
        topics = syllabus_tree[sec]["topics"]
        if top not in topics:
            errors.append(f"{qid}: topic '{top}' not in section '{sec}'")
            continue
        subs = topics[top]["subtopics"]
        if sub not in subs:
            errors.append(f"{qid}: subtopic '{sub}' not in topic '{top}'")

    if errors:
        print(f"\nERRORS ({len(errors)}):")
        for e in errors:
            print(f"  {e}")
        return

    included = []
    excluded = []

    for q in questions:
        qid = q["id"]
        if qid not in MAPPING:
            q_exc = copy.deepcopy(q)
            q_exc["exclusion_reason"] = "No mapping found"
            excluded.append(q_exc)
            continue

        sec, top, sub = MAPPING[qid]

        if sec == "EXCLUDED":
            q_exc = copy.deepcopy(q)
            q_exc["exclusion_reason"] = f"Topic not in GATE 2027 syllabus: {top}"
            excluded.append(q_exc)
            continue

        q_out = copy.deepcopy(q)
        q_out["section"] = sec
        q_out["topic"] = top
        q_out["subtopic"] = sub
        included.append(q_out)

    with open(DATA / "syllabus_tree.json", "w", encoding="utf-8") as f:
        json.dump(syllabus_tree, f, indent=2, ensure_ascii=False)
    print(f"\nSaved syllabus_tree.json")

    with open(DATA / "questions.json", "w", encoding="utf-8") as f:
        json.dump(included, f, indent=2, ensure_ascii=False)
    print(f"Saved questions.json ({len(included)} questions)")

    with open(DATA / "excluded_questions.json", "w", encoding="utf-8") as f:
        json.dump(excluded, f, indent=2, ensure_ascii=False)
    print(f"Saved excluded_questions.json ({len(excluded)} questions)")

    # Report
    print("\n" + "="*70)
    print("PHASE 2 REPORT: Syllabus Mapping to GATE 2027 BT")
    print("="*70)

    print(f"\nTotal questions: {len(questions)}")
    print(f"Included (in-syllabus): {len(included)}")
    print(f"Excluded (out-of-syllabus): {len(excluded)}")

    print("\n--- Questions by Section ---")
    section_counts = {}
    for q in included:
        sec = q["section"]
        section_counts[sec] = section_counts.get(sec, 0) + 1
    for sec in syllabus_tree:
        cnt = section_counts.get(sec, 0)
        print(f"  {sec}: {cnt}")

    print("\n--- Questions by Topic ---")
    topic_counts = {}
    for q in included:
        key = f"{q['section']} > {q['topic']}"
        topic_counts[key] = topic_counts.get(key, 0) + 1
    for key in sorted(topic_counts.keys()):
        print(f"  {key}: {topic_counts[key]}")

    print("\n--- Questions by Year ---")
    year_counts = {}
    for q in included:
        yr = q["year"]
        year_counts[yr] = year_counts.get(yr, 0) + 1
    for yr in sorted(year_counts.keys()):
        print(f"  {yr}: {year_counts[yr]}")

    print("\n--- Questions by Type ---")
    type_counts = {}
    for q in included:
        t = q["type"]
        type_counts[t] = type_counts.get(t, 0) + 1
    for t in sorted(type_counts.keys()):
        print(f"  {t}: {type_counts[t]}")

    print("\n--- Questions by Marks ---")
    marks_counts = {}
    for q in included:
        mk = q["marks"]
        marks_counts[mk] = marks_counts.get(mk, 0) + 1
    for mk in sorted(marks_counts.keys()):
        print(f"  {mk}-mark: {marks_counts[mk]}")

    if excluded:
        print(f"\n--- Excluded Questions ({len(excluded)}) ---")
        for q in excluded:
            print(f"  {q['id']}: {q['exclusion_reason']}")
    else:
        print("\n--- No questions excluded! All 260 fit the GATE 2027 syllabus. ---")

    print("\n--- Subtopics with question counts ---")
    sub_counts = {}
    for q in included:
        key = f"{q['topic']} > {q['subtopic']}"
        sub_counts[key] = sub_counts.get(key, 0) + 1
    for key in sorted(sub_counts.keys()):
        print(f"  {key}: {sub_counts[key]}")

    print("\n--- Syllabus subtopics with 0 questions ---")
    for sec_name, sec_data in syllabus_tree.items():
        for top_name, top_data in sec_data["topics"].items():
            for sub in top_data["subtopics"]:
                key = f"{top_name} > {sub}"
                if key not in sub_counts:
                    print(f"  [{sec_name}] {key}: 0")

    print("\n" + "="*70)
    print("Phase 2 complete.")

if __name__ == "__main__":
    main()
