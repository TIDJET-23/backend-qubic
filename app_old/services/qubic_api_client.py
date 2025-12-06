"""
Qubic API Client
Handles all interactions with Qubic blockchain endpoints
"""
import httpx
import asyncio
from typing import List, Optional, Dict, Any
from datetime import datetime
from app.models.qubic_models import (
    WalletBalance, Asset, AssetOwnership, TickInfo,
    SmartContractState, WalletData, NetworkSnapshot
)
from app.config import settings


class QubicAPIClient:
    """
    Client for interacting with Qubic blockchain API
    Consumes real endpoints from Qubic network
    """

    def __init__(self, base_url: str = None):
        self.base_url = base_url or settings.QUBIC_RPC_URL
        self.timeout = 30.0
        self.client = httpx.AsyncClient(timeout=self.timeout)

    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()

    # ==================== BALANCE ENDPOINTS ====================

    async def get_balance(self, identity: str) -> Optional[WalletBalance]:
        """
        GET /balances/{id}
        Balance du wallet pour analyse de stress ou accumulation
        """
        try:
            response = await self.client.get(f"{self.base_url}/balances/{identity}")
            response.raise_for_status()
            data = response.json()

            return WalletBalance(
                identity=identity,
                balance=data.get("balance", 0),
                tick=data.get("tick", 0),
                timestamp=datetime.utcnow()
            )
        except Exception as e:
            print(f"❌ Error fetching balance for {identity}: {e}")
            return None

    # ==================== ASSET ENDPOINTS ====================

    async def get_assets_possessed(self) -> List[Asset]:
        """
        GET /assets/possessed
        Mouvement des assets pour suivre le réseau
        """
        try:
            response = await self.client.get(f"{self.base_url}/assets/possessed")
            response.raise_for_status()
            data = response.json()

            assets = []
            for item in data.get("possessedAssets", []):
                assets.append(Asset(
                    name=item.get("assetName", ""),
                    issuer_identity=item.get("issuerIdentity", ""),
                    possessed_identity=item.get("possessedIdentity", ""),
                    number_of_units=item.get("numberOfUnits", 0),
                ))
            return assets
        except Exception as e:
            print(f"❌ Error fetching possessed assets: {e}")
            return []

    async def get_assets_owned(self) -> List[Asset]:
        """
        GET /assets/owned
        Possessions pour analyser les holdings et patterns
        """
        try:
            response = await self.client.get(f"{self.base_url}/assets/owned")
            response.raise_for_status()
            data = response.json()

            assets = []
            for item in data.get("ownedAssets", []):
                assets.append(Asset(
                    name=item.get("assetName", ""),
                    issuer_identity=item.get("issuerIdentity", ""),
                    owner_identity=item.get("ownerIdentity", ""),
                    number_of_units=item.get("numberOfUnits", 0),
                ))
            return assets
        except Exception as e:
            print(f"❌ Error fetching owned assets: {e}")
            return []

    async def get_assets_issued_by_identity(self, identity: str) -> List[Asset]:
        """
        GET /assets/{identity}/issued
        Assets émis par le wallet
        """
        try:
            response = await self.client.get(f"{self.base_url}/assets/{identity}/issued")
            response.raise_for_status()
            data = response.json()

            assets = []
            for item in data.get("issuedAssets", []):
                assets.append(Asset(
                    name=item.get("assetName", ""),
                    issuer_identity=identity,
                    number_of_units=item.get("numberOfUnits", 0),
                ))
            return assets
        except Exception as e:
            print(f"❌ Error fetching issued assets for {identity}: {e}")
            return []

    async def get_assets_owned_by_identity(self, identity: str) -> List[Asset]:
        """
        GET /assets/{identity}/owned
        Assets possédés par le wallet
        """
        try:
            response = await self.client.get(f"{self.base_url}/assets/{identity}/owned")
            response.raise_for_status()
            data = response.json()

            assets = []
            for item in data.get("ownedAssets", []):
                assets.append(Asset(
                    name=item.get("assetName", ""),
                    issuer_identity=item.get("issuerIdentity", ""),
                    owner_identity=identity,
                    number_of_units=item.get("numberOfUnits", 0),
                ))
            return assets
        except Exception as e:
            print(f"❌ Error fetching owned assets for {identity}: {e}")
            return []

    async def get_assets_possessed_by_identity(self, identity: str) -> List[Asset]:
        """
        GET /assets/{identity}/possessed
        Assets possédés physiquement
        """
        try:
            response = await self.client.get(f"{self.base_url}/assets/{identity}/possessed")
            response.raise_for_status()
            data = response.json()

            assets = []
            for item in data.get("possessedAssets", []):
                assets.append(Asset(
                    name=item.get("assetName", ""),
                    issuer_identity=item.get("issuerIdentity", ""),
                    possessed_identity=identity,
                    number_of_units=item.get("numberOfUnits", 0),
                ))
            return assets
        except Exception as e:
            print(f"❌ Error fetching possessed assets for {identity}: {e}")
            return []

    async def get_assets_ownerships(self) -> List[AssetOwnership]:
        """
        GET /assets/ownerships
        Relations entre wallets pour graphe social
        """
        try:
            response = await self.client.get(f"{self.base_url}/assets/ownerships")
            response.raise_for_status()
            data = response.json()

            ownerships = []
            for item in data.get("ownerships", []):
                ownerships.append(AssetOwnership(
                    asset_name=item.get("assetName", ""),
                    issuer_identity=item.get("issuerIdentity", ""),
                    owner_identity=item.get("ownerIdentity", ""),
                    number_of_shares=item.get("numberOfShares", 0),
                ))
            return ownerships
        except Exception as e:
            print(f"❌ Error fetching ownerships: {e}")
            return []

    # ==================== TICK INFO ====================

    async def get_tick_info(self) -> Optional[TickInfo]:
        """
        GET /tick-info
        Synchronisation temporelle des analyses
        """
        try:
            response = await self.client.get(f"{self.base_url}/tick-info")
            response.raise_for_status()
            data = response.json()

            return TickInfo(
                tick=data.get("tick", 0),
                timestamp=data.get("timestamp", 0),
                epoch=data.get("epoch", 0),
            )
        except Exception as e:
            print(f"❌ Error fetching tick info: {e}")
            return None

    # ==================== SMART CONTRACT ====================

    async def query_smart_contract(self, contract_index: int, input_type: int = 0, input_size: int = 0) -> Optional[SmartContractState]:
        """
        POST /querySmartContract
        Lecture des smart contracts pour simulations futures
        """
        try:
            payload = {
                "contractIndex": contract_index,
                "inputType": input_type,
                "inputSize": input_size,
            }
            response = await self.client.post(f"{self.base_url}/querySmartContract", json=payload)
            response.raise_for_status()
            data = response.json()

            return SmartContractState(
                contract_index=contract_index,
                state_data=data,
                tick=data.get("tick", 0),
            )
        except Exception as e:
            print(f"❌ Error querying smart contract {contract_index}: {e}")
            return None

    # ==================== BROADCAST (OPTIONAL) ====================

    async def broadcast_transaction(self, transaction_data: Dict[str, Any]) -> bool:
        """
        POST /broadcast-transaction
        Simulation de transactions sur testnet (optionnel)
        """
        try:
            response = await self.client.post(f"{self.base_url}/broadcast-transaction", json=transaction_data)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"❌ Error broadcasting transaction: {e}")
            return False

    # ==================== HIGH-LEVEL AGGREGATION ====================

    async def get_wallet_data(self, identity: str) -> WalletData:
        """
        Aggregate all wallet data from multiple endpoints
        """
        # Fetch all data concurrently
        balance_task = self.get_balance(identity)
        owned_task = self.get_assets_owned_by_identity(identity)
        possessed_task = self.get_assets_possessed_by_identity(identity)
        issued_task = self.get_assets_issued_by_identity(identity)

        balance, owned, possessed, issued = await asyncio.gather(
            balance_task, owned_task, possessed_task, issued_task
        )

        return WalletData(
            identity=identity,
            balance=balance,
            assets_owned=owned,
            assets_possessed=possessed,
            assets_issued=issued,
        )

    async def get_top_wallets(self, wallet_ids: List[str]) -> List[WalletData]:
        """
        Fetch data for multiple wallets concurrently
        """
        tasks = [self.get_wallet_data(wallet_id) for wallet_id in wallet_ids]
        return await asyncio.gather(*tasks)

    async def get_network_snapshot(self, top_wallet_ids: List[str]) -> NetworkSnapshot:
        """
        Create a complete network snapshot for the top wallets
        """
        tick_info = await self.get_tick_info()
        top_wallets = await self.get_top_wallets(top_wallet_ids)

        return NetworkSnapshot(
            top_wallets=top_wallets,
            tick_info=tick_info or TickInfo(tick=0, timestamp=0, epoch=0),
            total_wallets_tracked=len(top_wallet_ids),
        )
