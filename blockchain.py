"""
Name: Rachid Hankir
Student Number: 041142952
Course Name: Analysis and Design using Emerging Technologies
Course Code: 25F_CST8400_450
Assignment: Lab 1 - Blockchain and Ledger Implementation
File: blockchain.py
Professor: Steve Vaillancourt
Date: 2025-11-19

Description:
    Blockchain implementation managing a list of linked Block instances.
"""

# This class defines the blockchain implementation.

from block import Block
from transaction import Transaction
import datetime as date


class Blockchain:
    """Représente un registre (ledger) basé sur une chaîne de blocs."""

    def __init__(self):
        """Constructeur.

        Initialise la liste de blocs et crée le bloc Genesis.
        """
        self.blocks = []
        self.create_genesis_block()

    def create_genesis_block(self):
        """Crée et ajoute le bloc initial (Genesis) à la chaîne.

        Ce bloc de départ a des valeurs arbitraires (0,0,0) mais sert
        de point d'ancrage pour la suite de la blockchain.
        """
        genesis = Block(
            0,
            date.datetime.now(),
            Transaction(0, 0, 0),
            previous_hash="0",
        )
        self.blocks.append(genesis)

    def last_block(self):
        """Retourne le dernier bloc de la chaîne."""
        return self.blocks[-1]

    def create_block(self, transaction):
        """Crée un nouveau bloc pour une transaction donnée.

        :param transaction: instance de Transaction à inclure dans le bloc
        :return: nouveau bloc non encore ajouté à la chaîne
        """
        block = Block(
            self.last_block().index + 1,
            date.datetime.now(),
            transaction,
            self.last_block().hash(),
        )
        return block

    def add_block(self, block_to_add):
        """Ajoute un bloc existant à la chaîne.

        :param block_to_add: instance de Block déjà construite
        """
        self.blocks.append(block_to_add)

    def validate(self):
        """Valide l'intégrité de toute la blockchain.

        Pour chaque bloc:
          - vérifie que hash_value correspond bien au hachage recalculé
          - sauf pour le Genesis, vérifie que previous_hash correspond
            au hash_value du bloc précédent.
        En cas d'erreur, affiche 'Validation error!!' et retourne 1.
        Si tout est valide, affiche 'The ledger is authentic' et retourne 0.
        """
        # Parcours de tous les blocs par index
        for i in range(len(self.blocks)):
            current_block = self.blocks[i]

            # 1) Vérifier que le hash stocké correspond au hash recalculé
            recalculated_hash = current_block.hash()
            if current_block.hash_value != recalculated_hash:
                print("Validation error!!")
                return 1

            # 2) Vérifier le lien avec le bloc précédent (sauf pour Genesis)
            if i > 0:
                previous_block = self.blocks[i - 1]
                if current_block.previous_hash != previous_block.hash_value:
                    print("Validation error!!")
                    return 1

        # Si toutes les vérifications sont passées
        print("The ledger is authentic")
        return 0

    def __str__(self):
        """Construit une représentation textuelle de toute la chaîne."""
        description = ""
        for b in self.blocks:
            description += str(b) + "\n"
        return description
