import tempfile, unittest
from pathlib import Path
from patch_desk import sweep, route
def ticket(id, status="New", urgency="High"):
    return {"Ticket ID":id,"System / Script":"fictional","Problem":"fictional error",
            "Exact Error":"TEST error","Status":status,"Urgency":urgency,"Needs Owner Hands-On":"No"}
class PatchTest(unittest.TestCase):
    def test_intake_repeats_and_source_isolation(self):
        with tempfile.TemporaryDirectory() as d:
            db=Path(d)/"tickets.sqlite"
            a=ticket("PT-9001"); b=ticket("PT-9002",urgency="Down")
            rows={"PT-9001":a,"PT-9002":b}
            first=sweep("TestA",rows,db)
            self.assertEqual([x["ticket"] for x in first["changed"]],["PT-9002","PT-9001"])
            self.assertEqual(first["changed"][0]["related_ticket_ids"],sorted(rows))
            self.assertEqual(sweep("TestA",rows,db)["unchanged"],2)
            self.assertEqual(len(sweep("TestB",rows,db)["changed"]),2)
            a["Status"]="Fixed"
            changed=sweep("TestA",rows,db)["changed"]
            self.assertEqual(len(changed),1)
            self.assertIn("independent verification",changed[0]["next"])
            self.assertEqual(first["live_actions"],0)
    def test_owner_gate(self):
        t=ticket("PT-9003");t["Needs Owner Hands-On"]="Yes"
        self.assertIn("Owner action needed",route(t))
        t["Status"]="Test"
        self.assertIn("Test only",route(t))
if __name__=="__main__": unittest.main()
