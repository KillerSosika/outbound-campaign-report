# AI Interaction Log

## Tool Used
 Gemini

## Prompts

**Prompt 1:**
> Read the CSV `case4_outbound_campaign_hourly.csv` structure and explain the required mathematical calculations for median deviation without altering any files.

**Prompt 2:**
> Implement a Python script using standard libraries (`csv`, `statistics`) that reads the CSV and outputs:
> 1. Hours where `abandon_rate_pct > 3`.
> 2. Hours where `avg_talk_time_sec` deviates from the overall median by more than 40%.

**Prompt 3:**
> Review the script for edge cases such as missing data formatting, non-numeric values, and division by zero.

## Verification & Correction

The assistant initially proposed calculating the 40% threshold using a relative difference without the absolute value (`(talk_time - median) / median`). This would fail to capture negative deviations where talk time drops significantly below the median. 

I manually identified and corrected this by enforcing `abs(talk_time - median) / median > 0.40`, verified the outputs against the CSV test set locally, and reviewed the git diff prior to committing.