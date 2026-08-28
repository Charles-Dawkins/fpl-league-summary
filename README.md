# FPL League Summary

Automatically generates a weekly Fantasy Premier League league summary and publishes it to GitHub Pages.

## Features

- 🏆 League standings with rank movement
- 📊 Captain performance analysis
- 🪑 Bench points tracker
- 📈 Top performers of the week
- 🔄 Auto-updates every Tuesday at 9 AM UTC

## Setup

1. Update `fpl_weekly_summary.py` with your league ID
2. Commit and push to main branch
3. GitHub Actions will automatically run every Tuesday
4. View your summary at: `https://[username].github.io/fpl-league-summary/`

## Files

- `fpl_weekly_summary.py` - Fetches FPL data and generates summary
- `.github/workflows/fpl-summary.yml` - GitHub Actions workflow
- `index.html` - Hosted summary page

## Customization

Edit the league ID in `fpl_weekly_summary.py`:
```python
LEAGUE_ID = "YOUR_LEAGUE_ID"
```

Find your league ID at https://fantasy.premierleague.com/ - it's in the URL.
