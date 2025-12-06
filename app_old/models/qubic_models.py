"""
Qubic API Data Models
Models for data retrieved from Qubic blockchain endpoints
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


class WalletBalance(BaseModel):
    """Balance information for a wallet"""
    identity: str  # Wallet ID
    balance: int
    tick: int
    timestamp: Optional[datetime] = None


class Asset(BaseModel):
    """Asset information"""
    name: str
    issuer_identity: str
    owner_identity: Optional[str] = None
    possessed_identity: Optional[str] = None
    number_of_units: int
    unit_of_measurement: Optional[str] = None


class AssetOwnership(BaseModel):
    """Asset ownership relationship"""
    asset_name: str
    issuer_identity: str
    owner_identity: str
    number_of_shares: int


class TickInfo(BaseModel):
    """Tick information for synchronization"""
    tick: int
    timestamp: int
    epoch: int


class SmartContractState(BaseModel):
    """Smart contract state"""
    contract_index: int
    state_data: Dict[str, Any]
    tick: int


class WalletData(BaseModel):
    """Complete wallet data aggregation"""
    identity: str
    balance: Optional[WalletBalance] = None
    assets_owned: List[Asset] = []
    assets_possessed: List[Asset] = []
    assets_issued: List[Asset] = []
    ownerships: List[AssetOwnership] = []
    last_updated: datetime = Field(default_factory=datetime.utcnow)


class NetworkSnapshot(BaseModel):
    """Snapshot of the network state"""
    top_wallets: List[WalletData]
    tick_info: TickInfo
    total_wallets_tracked: int
    timestamp: datetime = Field(default_factory=datetime.utcnow)
