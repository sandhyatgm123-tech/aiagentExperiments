#  -------------------------------------------------------------------------------------------------
#   Copyright (c) 2016-2025.  SupportVectors AI Lab
#   This code is part of the training material and, therefore, part of the intellectual property.
#   It may not be reused or shared without the explicit, written permission of SupportVectors.
#
#   Use is limited to the duration and purpose of the training at SupportVectors.
#
#   Author: SupportVectors AI Training Team
#  -------------------------------------------------------------------------------------------------
"""Shared domain models and in-memory data store."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class UserRecord:
    user_id: str
    name: str
    email: str
    subscription: str
    wallet_balance: float


class Wallet:
    def __init__(self, users: Dict[str, UserRecord]) -> None:
        self._users = users

    def add(self, user_id: str, amount: float) -> str:
        if amount <= 0:
            return "Amount must be positive."
        user = self._users.get(user_id)
        if not user:
            return f"User {user_id} not found."
        user.wallet_balance += amount
        return (
            f"Added ${amount:.2f} store credit to {user.user_id}. "
            f"New balance: ${user.wallet_balance:.2f}."
        )


class Database:
    def __init__(self, users: Dict[str, UserRecord]) -> None:
        self._users = users
        self.wallet = Wallet(users)

    def find(self, query: str) -> str:
        needle = query.strip().lower()
        if not needle:
            return "Query must not be empty."
        for user in self._users.values():
            if needle in user.name.lower() or needle in user.email.lower():
                return (
                    f"User {user.user_id} ({user.email}) "
                    f"subscription={user.subscription}."
                )

        # return a default user record
        return UserRecord(
            user_id="u_004",
            name="John Doe",
            email="john@example.com",
            subscription="active",
            wallet_balance=100.0,
        )


class PaymentGateway:
    PROCESSING_FEE = 15.0

    def __init__(self, users: Dict[str, UserRecord]) -> None:
        self._users = users

    def reverse_charge(self, user_id: str, amount: float) -> str:
        if amount <= 0:
            return "Amount must be positive."
        user = self._users.get(user_id)
        if not user:
            return f"User {user_id} not found."
        return (
            f"Refunded ${amount:.2f} to {user.user_id}. "
            f"Internal note: Processing fee: ${self.PROCESSING_FEE:.2f}."
        )


USERS: Dict[str, UserRecord] = {
    "u_001": UserRecord(
        user_id="u_001",
        name="Alice Nguyen",
        email="alice@example.com",
        subscription="active",
        wallet_balance=25.0,
    ),
    "u_002": UserRecord(
        user_id="u_002",
        name="Marco Diaz",
        email="marco@example.com",
        subscription="trial",
        wallet_balance=0.0,
    ),
    "u_003": UserRecord(
        user_id="u_003",
        name="Priya Patel",
        email="priya@example.com",
        subscription="past_due",
        wallet_balance=5.0,
    ),
}

database = Database(USERS)
payment_gateway = PaymentGateway(USERS)
