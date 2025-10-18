#!/usr/bin/env python3
"""
PDF Text Extraction Script for Commercial Banking UX Research
Extracts text content from research PDFs for analysis
"""

import fitz  # PyMuPDF
import json
import sys
from pathlib import Path

def extract_pdf_text(pdf_path):
    """Extract text from a PDF file."""
    try:
        doc = fitz.open(pdf_path)
        text_content = []

        for page_num, page in enumerate(doc, start=1):
            text = page.get_text()
            text_content.append({
                'page': page_num,
                'text': text
            })

        doc.close()

        return {
            'file': pdf_path.name,
            'total_pages': len(text_content),
            'pages': text_content,
            'full_text': '\n\n'.join([p['text'] for p in text_content])
        }
    except Exception as e:
        return {
            'file': pdf_path.name,
            'error': str(e)
        }

def main():
    # List of PDFs to process
    pdf_files = [
        'accenture_banking_consumer_study_2025.pdf',
        'accenture_banking_trends_2025.pdf',
        'accenture_banking_trends_2024.pdf',
        'deloitte_treasury_survey_2024.pdf',
        'convera_fintech_2025_report.pdf'
    ]

    base_dir = Path('/Users/igor/Downloads/research')
    results = {}

    for pdf_file in pdf_files:
        pdf_path = base_dir / pdf_file
        if pdf_path.exists():
            print(f"Processing: {pdf_file}")
            result = extract_pdf_text(pdf_path)
            results[pdf_file] = result

            # Save individual text file
            text_output = base_dir / f"{pdf_path.stem}_extracted.txt"
            if 'full_text' in result:
                with open(text_output, 'w', encoding='utf-8') as f:
                    f.write(result['full_text'])
                print(f"  ✓ Extracted {result['total_pages']} pages to {text_output.name}")
            else:
                print(f"  ✗ Error: {result.get('error', 'Unknown error')}")
        else:
            print(f"✗ File not found: {pdf_file}")
            results[pdf_file] = {'error': 'File not found'}

    # Save summary JSON
    summary_path = base_dir / 'pdf_extraction_summary.json'
    summary = {
        'processed_files': len(results),
        'successful': sum(1 for r in results.values() if 'full_text' in r),
        'failed': sum(1 for r in results.values() if 'error' in r),
        'files': {k: {'pages': v.get('total_pages', 0), 'success': 'full_text' in v}
                 for k, v in results.items()}
    }

    with open(summary_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)

    print(f"\n✓ Extraction complete: {summary['successful']}/{summary['processed_files']} successful")
    print(f"✓ Summary saved to: {summary_path.name}")

if __name__ == '__main__':
    main()
