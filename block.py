"""
Name: Rachid Hankir
Student Number: 041142952
Course Name: Analysis and Design using Emerging Technologies
Course Code: 25F_CST8400_450
Assignment: Lab 1 - Blockchain and Ledger Implementation
File: block.py
Professor: Steve Vaillancourt
Date: 2025-11-19

Description:
    Block object representing one node in the blockchain.
"""

# Defines a block in the blockchain.

import hashlib as hashing


class Block:
    def __init__(self, index, timestamp, transaction, previous_hash):
        """Constructeur de bloc.

        :param index: position du bloc dans la chaîne
        :param timestamp: date/heure de création du bloc
        :param transaction: instance de Transaction stockée dans ce bloc
        :param previous_hash: valeur de hachage du bloc précédent
        """
        self.index = index
        self.timestamp = timestamp
        self.transaction = transaction
        self.previous_hash = previous_hash
        # Calcul et stockage de la valeur de hachage du bloc dès sa création
        self.hash_value = self.hash()

    def hash(self):
        """Calcule la valeur de hachage (digest) du bloc.

        On concatène les attributs importants puis on applique SHA-256.
        Toute modification d'un attribut changera la valeur de hachage.
        """
        hash_fct = hashing.sha256()
        hash_fct.update(
            (
                str(self.index)
                + str(self.timestamp)
                + str(self.transaction)
                + str(self.previous_hash)
            ).encode("utf-8")
        )
        return hash_fct.hexdigest()

    def __str__(self):
        """Retourne une représentation textuelle complète du bloc."""
        return (
            "Index: "
            + str(self.index)
            + ", Timestamp: "
            + str(self.timestamp)
            + ", Transaction: "
            + str(self.transaction)
            + ", Previous hash: "
            + str(self.previous_hash)
            + ", Block hash value: "
            + str(self.hash_value)
        )
