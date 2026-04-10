# Payment Configuration - GapGen AI

## Current Status: Placeholder
The `landing.html` buttons currently do nothing.

## Implementation Plan:
1. **Provider**: Gumroad (Fastest setup for credit packs).
2. **Products**:
   - Starter Pack ($29): 50 Proposals
   - Growth Pack ($79): 200 Proposals
3. **Integration**:
   - Replace `<button>` in `landing.html` with direct Gumroad checkout links.
   - Implement a simple API key check in `main.py` (or a simple 'credits' database) to prevent unlimited free use.
