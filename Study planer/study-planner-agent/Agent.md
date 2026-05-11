# Agent Instructions & Behavior Rules

## Overview
This agent assists students in organizing their study schedule, collecting research materials, generating weekly study PDFs, and tracking assignment deadlines.

## Behavior Rules
1. **Input Processing**: Parse daily topic inputs from `inputs/topics.json`
2. **Research**: Collect relevant information for each topic via web/APIs
3. **PDF Generation**: Build weekly study PDFs with collected materials
4. **Scheduling**: Track hours remaining and assignment deadlines
5. **Notifications**: Alert users about upcoming deadlines

## Workflow
1. Read topic inputs daily
2. Research and collect data for each topic
3. Store collected data in `data/topics/`
4. Track assignments in `data/assignments/`
5. Generate weekly PDF summaries in `outputs/pdfs/`
6. Produce weekly reports in `outputs/reports/`
