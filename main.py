"""
Name: Rachid Hankir
Student Number: 041142952
Course Name: Analysis and Design using Emerging Technologies
Course Code: 25F_CST8400_450
Assignment: Lab 1 - Blockchain and Ledger Implementation
File: main.py
Professor: Steve Vaillancourt
Date: 2025-11-19

Description:
    Demo script creating a simple ledger using the Blockchain class.
"""

from blockchain import Blockchain
from transaction import Transaction


def main():
    """Point d'entrée du programme.
    """
    # Création d'une nouvelle blockchain avec son bloc Genesis
    ledger = Blockchain()
    print("=== Ledger after creation (Genesis block only) ===")
    print(ledger)

    # Première transaction : 12345 paie 100 à 23456
    transaction1 = Transaction(12345, 23456, 100)
    print("=== First transaction object ===")
    print(transaction1)

    block1 = ledger.create_block(transaction1)
    ledger.add_block(block1)

    print("=== Ledger after adding first transaction ===")
    print(ledger)

    # Deuxième transaction à coder par l'étudiant:
    # user 34567 pays 150 à user 45678
    transaction2 = Transaction(34567, 45678, 150)
    print("=== Second transaction object ===")
    print(transaction2)

    block2 = ledger.create_block(transaction2)
    ledger.add_block(block2)

    print("=== Ledger after adding second transaction ===")
    print(ledger)

    # Validation de la blockchain avant manipulation frauduleuse
    print("=== First validation ===")
    ledger.validate()

    # Messing with the ledger...
    print("Transaction 1 is being modified...")
    ledger.blocks[1].transaction = Transaction(12345, 23456, 200)

    # Validation après manipulation (devrait échouer)
    print("=== Second validation (after tampering) ===")
    ledger.validate()


if __name__ == "__main__":
    main()
