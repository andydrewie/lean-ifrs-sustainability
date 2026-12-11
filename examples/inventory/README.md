# Can a supplier estimate enter the buyer’s emissions inventory?

**Yes, as one contribution to Category 1.** In this invented example, Alder Works buys one lot of components from Briar Metals. The supplier estimates **12,500 kgCO₂e** for that lot. Alder Works can stage **12.5 tCO₂e** in its purchased-goods ledger after matching the record to the intended entity, period and measurement basis. The estimate already belongs entirely to this purchase. No additional allocation is needed. [Editable hand-off request](input.json) · [Generated ledger row](output.json)

### Follow one amount

| | Supplier estimate | Alder Works ledger |
| --- | --- | --- |
| What the figure covers | Component lot H, purchase order AW-841 | Contribution to purchased goods and services, Category 1 |
| Gross emissions | 12,500 kgCO₂e | **12.5 tCO₂e** |
| Supplier model sensitivity | 10,000–15,000 kgCO₂e | **10–15 tCO₂e** with the same interpretation |
| Where the number came from | Briar Metals estimate BM-17, revision 2, line 4 | Source reference, purchase, method and allocation remain attached to row AW-PUR-26-041 |

The transfer divides the estimate and both ends of the range by 1,000. The supplier’s range describes how its model responds to changed assumptions. Changing the unit adds no measurement precision. The source labels the original amount as gross. An estimate already reduced by offsets would need separate evidence for the gross amount.

The source and receiving ledger both identify Alder Works, its FY2026 procurement perimeter, the calendar year ending 31 December 2026, the product stages from cradle to supplier gate and the 100-year GWP basis from IPCC AR6. Those are stipulated facts about this example. In a live hand-off a preparer would have to substantiate them from the underlying records.

### Where the hand-off stops

| Change to the request | Result | What the preparer needs |
| --- | --- | --- |
| Remove the buyer’s boundary, change the stages covered, or change the entity, period or GWP basis | Blocked before conversion | Evidence that the source and destination cover the same activities on the same basis, or a documented adjustment |
| Supply a net figure | Blocked before conversion | A traceable gross estimate |
| Request a Category 1 total | Blocked before conversion | Evidence of coverage of the buyer’s other in-scope purchases, allocations and checks for overlap |
| Request the company’s Scope 3 total | Blocked before conversion | A reconciled inventory across the relevant categories, plus a basis for exclusions and checks for gaps or double counting |

A single supplier lot cannot establish how much the buyer purchased from other suppliers, or its emissions from other value-chain activities such as transport and use of sold products. **The hand-off ends at the ledger row.** Whether an amount belongs in a particular disclosure requires a separate reporting assessment. For the measurement background and the disclosure context, see the official sources. [GHG Protocol Scope 3 Calculation Guidance](https://ghgprotocol.org/scope-3-calculation-guidance-2) · [IFRS S2, June 2023, paragraph B38](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_B38)

### Try a change

From this directory, run the following commands with Python 3. The first renders the baseline ledger row as JSON. The second verifies the checked-in output and exercises eight changes that must stop the hand-off.

```sh
python3 handoff.py
python3 handoff.py --check
```

To try a blocked request, copy `input.json` to `trial.json`, change the destination’s `aggregation` from `category_contribution` to `entity_scope3_total`, and run `python3 handoff.py trial.json`. The tool returns this result and exits with status 1. [Hand-off script](handoff.py)

```json
{
  "status": "blocked",
  "reason": "One purchase line can only be staged as a category contribution"
}
```
