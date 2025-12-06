"""
Qubic Blockchain Data Models
Modèles pour les données récupérées depuis l'API Qubic
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


class WalletBalance(BaseModel):
    """Modèle pour le solde d'un wallet"""
    identity: str
    balance: int
    tick: int
    timestamp: Optional[datetime] = None


class Asset(BaseModel):
    """Modèle pour un asset"""
    name: str
    issuer_identity: str
    owner_identity: Optional[str] = None
    possessed_identity: Optional[str] = None
    number_of_units: int
    unit_of_measurement: Optional[str] = None


class AssetOwnership(BaseModel):
    """Modèle pour la relation de propriété d'assets"""
    asset_name: str
    issuer_identity: str
    owner_identity: str
    number_of_shares: int


class TickInfo(BaseModel):
    """Modèle pour les informations de tick"""
    tick: int
    timestamp: int
    epoch: int


class SmartContractState(BaseModel):
    """Modèle pour l'état d'un smart contract"""
    contract_index: int
    state_data: Dict[str, Any]
    tick: int


class WalletData(BaseModel):
    """Agrégation complète des données d'un wallet"""
    identity: str
    balance: Optional[WalletBalance] = None
    assets_owned: List[Asset] = []
    assets_possessed: List[Asset] = []
    assets_issued: List[Asset] = []
    ownerships: List[AssetOwnership] = []
    last_updated: datetime = Field(default_factory=datetime.utcnow)


class NetworkSnapshot(BaseModel):
    """Snapshot de l'état du réseau"""
    top_wallets: List[WalletData]
    tick_info: TickInfo
    total_wallets_tracked: int
    timestamp: datetime = Field(default_factory=datetime.utcnow)
