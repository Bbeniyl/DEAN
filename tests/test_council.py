import json
import tempfile
import unittest
from pathlib import Path

from deal_hunter.council import build_council_packet, save_council_packet
from deal_hunter.models import DealCandidate


class CouncilPacketTests(unittest.TestCase):
    def test_packet_has_ten_roles_and_no_api_mode(self):
        candidate = DealCandidate(title="מכונה תעשייתית", source_url="https://example.org/item")
        packet = build_council_packet(candidate)
        self.assertEqual(len(packet["council"]), 10)
        self.assertEqual(packet["mode"], "offline_no_model_api")
        self.assertIsNone(packet["calculation"]["estimated_net_profit"])
        self.assertIn("כל העלויות", packet["evidence_gaps"])

    def test_profit_requires_all_cost_inputs(self):
        candidate = DealCandidate(
            title="Lot", source_url="https://example.org/lot",
            asking_price=100, estimated_resale_value=180,
            estimated_costs=30, evidence=["seller listing"],
        )
        packet = build_council_packet(candidate)
        self.assertEqual(packet["calculation"]["estimated_net_profit"], 50)
        self.assertGreater(packet["calculation"]["priority_score"], 0)

    def test_packet_can_be_saved(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = save_council_packet(
                DealCandidate(title="Test", source_url="https://example.org"),
                Path(tmp) / "packet.json",
            )
            self.assertTrue(path.exists())
            self.assertEqual(json.loads(path.read_text())["mode"], "offline_no_model_api")


if __name__ == "__main__":
    unittest.main()
