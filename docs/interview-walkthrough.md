# Interview Walkthrough

## 60-Second Version

This lab shows how I think about detection engineering. I wrote a catalog of detections with severity, data source, logic, thresholds, triage steps, and tuning notes, then added a Python validator to make sure each detection has the minimum information a SOC team needs.

## Deep-Dive Explanation

1. Start with a suspicious behavior.
2. Identify the required log source.
3. Define threshold and severity.
4. Write triage questions an analyst should answer.
5. Add tuning guidance to reduce false positives.
6. Validate the detection catalog format.

## Good Interview Questions

- What makes a detection actionable?
- How would you reduce false positives?
- How would you test these detections?
- Which detections should be high severity and why?

