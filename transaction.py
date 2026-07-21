"""
Name: Rachid Hankir
Student Number: 041142952
Course Name: Analysis and Design using Emerging Technologies
Course Code: 25F_CST8400_450
Assignment: Lab 1 - Blockchain and Ledger Implementation
File: transaction.py
Professor: Steve Vaillancourt
Date: 2025-11-19

Description:
    Transaction object used to store transfer information inside a block.
"""

# Defines a transaction object to store in a block.
class Transaction:
    def __init__(self, sender_id, receiver_id, amount):
        """Constructeur de transaction.

        :param sender_id: identifiant du payeur
        :param receiver_id: identifiant du receveur
        :param amount: montant transféré
        """
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.amount = amount

    def __str__(self):
        """Retourne une représentation textuelle de la transaction.

        Format: sender_id,receiver_id,amount
        """
        return str(self.sender_id) + "," + str(self.receiver_id) + "," + str(self.amount)
