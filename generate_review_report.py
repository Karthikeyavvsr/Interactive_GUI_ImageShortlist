#!/usr/bin/env python3
"""
Generate Review Report
Creates a comprehensive report of the review process
"""

import json
import os
from datetime import datetime

def generate_report():
    """Generate HTML report from review data."""
    review_file = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Desktop/SidePro/review_data.json"

    if not os.path.exists(review_file):
        print("No review data found. Run the review tool first.")
        return

    with open(review_file, 'r') as f:
        data = json.load(f)

    approved = data.get('approved', [])
    use_original = data.get('use_original', [])
    needs_work = data.get('needs_work', {})

    total_reviewed = len(approved) + len(use_original) + len(needs_work)

    # Generate HTML report
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Image Review Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 1200px;
            margin: 20px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background-color: #2196F3;
            color: white;
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 20px;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
            margin-bottom: 20px;
        }}
        .stat-card {{
            background: white;
            padding: 20px;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .stat-number {{
            font-size: 36px;
            font-weight: bold;
            margin: 10px 0;
        }}
        .stat-label {{
            color: #666;
            font-size: 14px;
        }}
        .approved {{ color: #4CAF50; }}
        .original {{ color: #2196F3; }}
        .needs-work {{ color: #FF9800; }}
        .total {{ color: #9C27B0; }}
        .section {{
            background: white;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .section h2 {{
            margin-top: 0;
            border-bottom: 2px solid #eee;
            padding-bottom: 10px;
        }}
        .needs-work-item {{
            background: #fff3cd;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #FF9800;
            border-radius: 3px;
        }}
        .filename {{
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }}
        .notes {{
            color: #666;
            font-style: italic;
        }}
        .image-list {{
            column-count: 3;
            column-gap: 20px;
        }}
        .image-list li {{
            break-inside: avoid;
            padding: 5px 0;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📊 Image Review Report</h1>
        <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    </div>

    <div class="stats">
        <div class="stat-card">
            <div class="stat-label">Total Reviewed</div>
            <div class="stat-number total">{total_reviewed}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">✅ Approved</div>
            <div class="stat-number approved">{len(approved)}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">🔄 Use Original</div>
            <div class="stat-number original">{len(use_original)}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">⚠️ Needs Work</div>
            <div class="stat-number needs-work">{len(needs_work)}</div>
        </div>
    </div>

    <div class="section">
        <h2>⚠️ Images Needing Work ({len(needs_work)})</h2>
"""

    if needs_work:
        for filename, notes in sorted(needs_work.items()):
            html += f"""
        <div class="needs-work-item">
            <div class="filename">{filename}</div>
            <div class="notes">"{notes}"</div>
        </div>
"""
    else:
        html += "<p>No images flagged for additional work.</p>"

    html += """
    </div>

    <div class="section">
        <h2>✅ Approved Images ({})
</h2>
        <ul class="image-list">
""".format(len(approved))

    for img in sorted(approved):
        html += f"            <li>{img}</li>\n"

    html += """
        </ul>
    </div>

    <div class="section">
        <h2>🔄 Using Original Images ({})</h2>
        <ul class="image-list">
""".format(len(use_original))

    for img in sorted(use_original):
        html += f"            <li>{img}</li>\n"

    html += """
        </ul>
    </div>

    <div class="section">
        <h2>📋 Summary</h2>
        <ul>
            <li><strong>Total Images Reviewed:</strong> {}</li>
            <li><strong>AI Enhanced Approved:</strong> {} ({:.1f}%)</li>
            <li><strong>Original Preferred:</strong> {} ({:.1f}%)</li>
            <li><strong>Needs Enhancement:</strong> {} ({:.1f}%)</li>
        </ul>
    </div>
</body>
</html>
""".format(
        total_reviewed,
        len(approved),
        len(approved) / total_reviewed * 100 if total_reviewed > 0 else 0,
        len(use_original),
        len(use_original) / total_reviewed * 100 if total_reviewed > 0 else 0,
        len(needs_work),
        len(needs_work) / total_reviewed * 100 if total_reviewed > 0 else 0
    )

    # Save report
    report_path = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Desktop/SidePro/review_report.html"
    with open(report_path, 'w') as f:
        f.write(html)

    print("="*60)
    print("Review Report Generated!")
    print("="*60)
    print(f"\nReport saved to: {report_path}")
    print(f"\nTotal Reviewed: {total_reviewed}")
    print(f"  ✅ Approved: {len(approved)}")
    print(f"  🔄 Use Original: {len(use_original)}")
    print(f"  ⚠️ Needs Work: {len(needs_work)}")
    print("\nOpen the HTML file in your browser to view the full report.")
    print("="*60)

    # Also create a text file with just "needs work" items for easy batch processing
    if needs_work:
        needs_work_txt = "/Users/sairamkarthikeyavajapeyayajuluvenkata/Desktop/SidePro/needs_work_list.txt"
        with open(needs_work_txt, 'w') as f:
            f.write("Images Needing Additional Work\n")
            f.write("="*60 + "\n\n")
            for filename, notes in sorted(needs_work.items()):
                f.write(f"File: {filename}\n")
                f.write(f"Notes: {notes}\n")
                f.write("-"*60 + "\n\n")
        print(f"\nNotes also saved to: {needs_work_txt}")

if __name__ == "__main__":
    generate_report()
