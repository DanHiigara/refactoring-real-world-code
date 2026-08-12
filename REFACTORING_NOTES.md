# Refactoring Notes

## 1. Characterize before changing
The legacy function is short but mixes validation, discounts, coupons, tax and representation. Tests first pin down current behavior.

## 2. Introduce domain types
`LineItem` makes invalid state easier to reject. `Decimal` replaces binary floating point for currency.

## 3. Extract the service boundary
Pricing policy now has a dedicated entry point that can be injected into APIs or jobs without coupling domain logic to a web framework.

## 4. Trade-off
The refactor introduces more types and files. That cost is justified when rules grow, multiple adapters consume pricing, or auditability matters; for a five-line script it would be needless ceremony.
