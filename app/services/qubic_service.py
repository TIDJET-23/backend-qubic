"""
Qubic Service
HTTP Client for Qubic API - Fetches raw data
"""
import httpx
from typing import List, Dict, Any, Optional
from app.config.settings import settings


class QubicService:
    """
    Service to interact with Qubic API

    Responsibilities:
    - Make HTTP requests to Qubic API
    - Fetch raw wallet data
    - No business logic, just data retrieval
    """

    def __init__(self):
        self.base_url = settings.QUBIC_RPC_URL
        self.timeout = 30.0
        self.top_wallets_count = settings.TOP_WALLETS_COUNT

    async def _fetch(self, endpoint: str) -> Dict[str, Any]:
        """
        Make HTTP request to Qubic API

        Args:
            endpoint: API endpoint (e.g., "/balances/WALLET_ID")

        Returns:
            dict: JSON response from API
        """
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.get(f"{self.base_url}{endpoint}")
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError as e:
                print(f"❌ Error fetching {endpoint}: {e}")
                return {}

    async def get_balance(self, wallet_id: str) -> Optional[Dict[str, Any]]:
        """
        GET /balances/{id}
        Fetch wallet balance

        Args:
            wallet_id: Wallet ID

        Returns:
            dict: {"balance": int, "tick": int, ...}
        """
        return await self._fetch(f"/balances/{wallet_id}")

    async def get_assets_possessed(self) -> List[Dict[str, Any]]:
        """
        GET /assets/possessed
        Fetch all possessed assets

        Returns:
            list: List of possessed assets
        """
        result = await self._fetch("/assets/possessed")
        return result.get("possessedAssets", [])

    async def get_assets_owned(self) -> List[Dict[str, Any]]:
        """
        GET /assets/owned
        Fetch all owned assets

        Returns:
            list: List of owned assets
        """
        result = await self._fetch("/assets/owned")
        return result.get("ownedAssets", [])

    async def get_assets_issued_by(self, wallet_id: str) -> List[Dict[str, Any]]:
        """
        GET /assets/{identity}/issued
        Fetch assets issued by a wallet

        Args:
            wallet_id: Wallet ID

        Returns:
            list: List of issued assets
        """
        result = await self._fetch(f"/assets/{wallet_id}/issued")
        return result.get("issuedAssets", [])

    async def get_assets_owned_by(self, wallet_id: str) -> List[Dict[str, Any]]:
        """
        GET /assets/{identity}/owned
        Fetch assets owned by a wallet

        Args:
            wallet_id: Wallet ID

        Returns:
            list: List of owned assets
        """
        result = await self._fetch(f"/assets/{wallet_id}/owned")
        return result.get("ownedAssets", [])

    async def get_assets_possessed_by(self, wallet_id: str) -> List[Dict[str, Any]]:
        """
        GET /assets/{identity}/possessed
        Fetch assets physically possessed by a wallet

        Args:
            wallet_id: Wallet ID

        Returns:
            list: List of possessed assets
        """
        result = await self._fetch(f"/assets/{wallet_id}/possessed")
        return result.get("possessedAssets", [])

    async def get_assets_ownerships(self) -> List[Dict[str, Any]]:
        """
        GET /assets/ownerships
        Fetch all asset ownership relationships

        Returns:
            list: List of ownership relationships
        """
        result = await self._fetch("/assets/ownerships")
        return result.get("ownerships", [])

    async def get_tick_info(self) -> Optional[Dict[str, Any]]:
        """
        GET /tick-info
        Fetch current tick information

        Returns:
            dict: {"tick": int, "timestamp": int, "epoch": int}
        """
        return await self._fetch("/tick-info")

    async def query_smart_contract(
        self,
        contract_index: int,
        input_type: int = 0,
        input_size: int = 0
    ) -> Optional[Dict[str, Any]]:
        """
        POST /querySmartContract
        Query a smart contract

        Args:
            contract_index: Contract index
            input_type: Input type
            input_size: Input size

        Returns:
            dict: Smart contract state
        """
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.post(
                    f"{self.base_url}/querySmartContract",
                    json={
                        "contractIndex": contract_index,
                        "inputType": input_type,
                        "inputSize": input_size
                    }
                )
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError as e:
                print(f"❌ Error querying contract {contract_index}: {e}")
                return {}

    async def get_wallet_data(self, wallet_id: str) -> Dict[str, Any]:
        """
        Fetch all data for a single wallet at once

        Args:
            wallet_id: Wallet ID

        Returns:
            dict: {
                "balance": {...},
                "assets_owned": [...],
                "assets_possessed": [...],
                "assets_issued": [...]
            }
        """
        # Fetch all data in parallel
        import asyncio

        balance, owned, possessed, issued = await asyncio.gather(
            self.get_balance(wallet_id),
            self.get_assets_owned_by(wallet_id),
            self.get_assets_possessed_by(wallet_id),
            self.get_assets_issued_by(wallet_id),
            return_exceptions=True
        )

        return {
            "wallet_id": wallet_id,
            "balance": balance if not isinstance(balance, Exception) else None,
            "assets_owned": owned if not isinstance(owned, Exception) else [],
            "assets_possessed": possessed if not isinstance(possessed, Exception) else [],
            "assets_issued": issued if not isinstance(issued, Exception) else []
        }

    async def get_top_wallets_data(self, wallet_ids: List[str]) -> List[Dict[str, Any]]:
        """
        Fetch data for multiple wallets in parallel

        Args:
            wallet_ids: List of wallet IDs

        Returns:
            list: List of wallet data
        """
        import asyncio

        tasks = [self.get_wallet_data(wallet_id) for wallet_id in wallet_ids]
        return await asyncio.gather(*tasks, return_exceptions=True)

    async def get_network_snapshot(self) -> Dict[str, Any]:
        """
        Fetch complete network snapshot

        Returns:
            dict: {
                "tick_info": {...},
                "top_wallets": [...],
                "ownerships": [...]
            }
        """
        import asyncio

        # TODO: Fetch real list of top 50 wallets
        # For now, mock the IDs
        top_wallet_ids = [f"WALLET_{i:03d}" for i in range(self.top_wallets_count)]

        tick_info, wallets_data, ownerships = await asyncio.gather(
            self.get_tick_info(),
            self.get_top_wallets_data(top_wallet_ids),
            self.get_assets_ownerships(),
            return_exceptions=True
        )

        return {
            "tick_info": tick_info if not isinstance(tick_info, Exception) else None,
            "top_wallets": [w for w in wallets_data if not isinstance(w, Exception)],
            "ownerships": ownerships if not isinstance(ownerships, Exception) else [],
            "timestamp": None  # Will be added by orchestrator service
        }
