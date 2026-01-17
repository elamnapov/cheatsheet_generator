"""
Automated 50-Topic Cheatsheet Generator

Generates comprehensive interview cheatsheets by:
1. Getting 50 key topics from the LLM for a subject
2. Iteratively expanding each topic with formulas, derivations, and concepts
3. Building a single HTML cheatsheet progressively
4. Saving after each topic (safe to quit anytime!)

Priority: Mistral AI (FREE) → Claude (Pro) → Groq (FREE)
"""

import os
import json
import re
import time
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, List

# Try importing all APIs
try:
    from mistralai import Mistral
    MISTRAL_AVAILABLE = True
except ImportError:
    MISTRAL_AVAILABLE = False
    print("⚠️  mistralai not installed. Install with: pip install mistralai")

try:
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False
    print("⚠️  anthropic not installed. Install with: pip install anthropic")

try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False
    print("⚠️  groq not installed. Install with: pip install groq")


class AutoCheatsheetGenerator:
    """
    Automatically generates comprehensive 50-topic cheatsheets.
    """
    
    def __init__(self, 
                 mistral_api_key: Optional[str] = None,
                 claude_api_key: Optional[str] = None,
                 groq_api_key: Optional[str] = None,
                 output_dir: str = "cheatsheets"):
        """Initialize the generator."""
        
        # Get API keys
        self.mistral_api_key = mistral_api_key or os.environ.get("MISTRAL_API_KEY")
        self.claude_api_key = claude_api_key or os.environ.get("ANTHROPIC_API_KEY")
        self.groq_api_key = groq_api_key or os.environ.get("GROQ_API_KEY")
        
        # Initialize clients
        self.mistral_client = None
        self.claude_client = None
        self.groq_client = None
        
        if self.mistral_api_key and MISTRAL_AVAILABLE:
            self.mistral_client = Mistral(api_key=self.mistral_api_key)
            print("✓ Mistral AI initialized (FREE!)")
        
        if self.claude_api_key and ANTHROPIC_AVAILABLE:
            self.claude_client = Anthropic(api_key=self.claude_api_key)
            print("✓ Claude API initialized")
        
        if self.groq_api_key and GROQ_AVAILABLE:
            self.groq_client = Groq(api_key=self.groq_api_key)
            print("✓ Groq API initialized")
        
        if not self.mistral_client and not self.claude_client and not self.groq_client:
            raise ValueError("At least one API key must be provided!")
        
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        self.current_api = None
        self.topics_list = []
        self.completed_topics = []
        
        print(f"📁 Output directory: {self.output_dir.absolute()}")
        print(f"🎯 Priority: Mistral → Claude → Groq")

    def call_api(self, prompt: str, system_prompt: str = "") -> Optional[str]:
        """
        Call API with automatic fallback.
        Priority: Mistral → Claude → Groq
        """
        response_text = None
        
        # Try Mistral
        if self.mistral_client:
            try:
                messages = []
                if system_prompt:
                    messages.append({"role": "system", "content": system_prompt})
                messages.append({"role": "user", "content": prompt})
                
                response = self.mistral_client.chat.complete(
                    model="mistral-large-latest",
                    messages=messages,
                    temperature=0.7,
                    max_tokens=16000,
                )
                self.current_api = "mistral"
                return response.choices[0].message.content
            except Exception as e:
                if "rate" not in str(e).lower():
                    print(f"⚠️  Mistral error: {e}")
        
        # Try Claude
        if self.claude_client:
            try:
                messages = [{"role": "user", "content": prompt}]
                response = self.claude_client.messages.create(
                    model="claude-sonnet-4-20250514",
                    max_tokens=16000,
                    system=system_prompt if system_prompt else "You are a helpful assistant.",
                    messages=messages
                )
                self.current_api = "claude"
                return response.content[0].text
            except Exception as e:
                if "rate" not in str(e).lower():
                    print(f"⚠️  Claude error: {e}")
        
        # Try Groq
        if self.groq_client:
            try:
                messages = []
                if system_prompt:
                    messages.append({"role": "system", "content": system_prompt})
                messages.append({"role": "user", "content": prompt})
                
                response = self.groq_client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=messages,
                    temperature=0.7,
                    max_tokens=8000,
                )
                self.current_api = "groq"
                return response.choices[0].message.content
            except Exception as e:
                print(f"⚠️  Groq error: {e}")
        
        return None

    def get_50_topics(self, subject: str, target_roles: str = None) -> List[str]:
        """
        Get list of 50 key topics for the subject.
        
        Args:
            subject: The subject area
            target_roles: Target roles (default: quant researcher at hedge funds/tech/banks)
        
        Returns:
            List of 50 topic titles
        """
        if not target_roles:
            target_roles = "quantitative researcher interview at top hedge funds, AI tech companies and investment banks"
        
        prompt = f"""Give me a list of 50 key topics, formulas, and derivations on {subject} that are needed for a {target_roles}.

Please provide ONLY a numbered list (1-50) with clear, concise topic titles. Each topic should be specific enough to expand into a detailed section. Format:

1. Topic Title
2. Another Topic Title
...
50. Final Topic Title

Just the list, no additional explanation."""

        print(f"\n🔍 Getting 50 topics for: {subject}")
        print(f"🎯 Target: {target_roles}")
        print(f"⏳ Please wait...")
        
        response = self.call_api(prompt)
        
        if not response:
            print("❌ Failed to get topics from all APIs")
            return []
        
        print(f"✓ Got response from {self.current_api.upper()}")
        
        # Parse the numbered list
        topics = []
        lines = response.strip().split('\n')
        
        for line in lines:
            # Match patterns like "1.", "1)", "1 -", etc.
            match = re.match(r'^\s*\d+[\.\)]\s*(.+)$', line.strip())
            if match:
                topic = match.group(1).strip()
                if topic:
                    topics.append(topic)
        
        print(f"\n✓ Extracted {len(topics)} topics")
        
        if len(topics) < 40:
            print("⚠️  Warning: Got fewer than 40 topics. Results may be incomplete.")
        
        return topics[:50]  # Ensure max 50

    def expand_topic(self, subject: str, topic_number: int, topic_title: str, 
                     existing_html: str = "") -> str:
        """
        Expand a single topic into detailed content.
        
        Returns:
            HTML section for this topic
        """
        prompt = f"""I'm creating a comprehensive cheatsheet on {subject}. This is topic {topic_number} of 50.

Topic: {topic_title}

Please provide a detailed explanation including:
1. Key concepts and definitions
2. Important formulas (in LaTeX notation)
3. Derivations (step-by-step where relevant)
4. Practical applications
5. Common pitfalls or important notes

Format as HTML that will be inserted into a larger document. Use:
- <h3> for the topic title
- <div class="definition"> for definitions
- <div class="formula"> for key formulas
- <div class="example"> for worked examples
- <div class="note"> for important notes
- MathJax for math: \\(...\\) for inline, \\[...\\] for display

Provide ONLY the HTML section for this topic (no full HTML document, no <!DOCTYPE>, no <html> tags).
Start directly with <h3>{topic_title}</h3> and include all content for this topic."""

        print(f"\n{'='*70}")
        print(f"📝 Topic {topic_number}/50: {topic_title}")
        print(f"{'='*70}")
        print(f"⏳ Generating content...")
        
        response = self.call_api(prompt, system_prompt="""You are an expert educator creating detailed technical cheatsheets.
Provide clear, comprehensive explanations with proper mathematical notation.
Use HTML with appropriate CSS classes for styling.""")
        
        if not response:
            print(f"❌ Failed to generate content for topic {topic_number}")
            return ""
        
        print(f"✓ Generated content from {self.current_api.upper()}")
        
        # Extract HTML content (remove any markdown code fences)
        html_content = response
        html_content = re.sub(r'```html\s*', '', html_content)
        html_content = re.sub(r'```\s*$', '', html_content)
        html_content = html_content.strip()
        
        return html_content

    def create_html_template(self, subject: str) -> str:
        """Create the HTML template with header and styling."""
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{subject} - Interview Cheatsheet</title>
    
    <!-- MathJax for LaTeX rendering -->
    <script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
    <script>
        MathJax = {{
            tex: {{
                inlineMath: [['\\\\(', '\\\\)']],
                displayMath: [['\\\\[', '\\\\]']]
            }}
        }};
    </script>
    
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', 'Arial', sans-serif;
            line-height: 1.7;
            color: #2c3e50;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 50px;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            
            /* Two-column layout */
            column-count: 2;
            column-gap: 40px;
        }}
        
        h1 {{
            color: #667eea;
            font-size: 2.5em;
            margin-bottom: 10px;
            border-bottom: 4px solid #667eea;
            padding-bottom: 15px;
            column-span: all;
        }}
        
        .subtitle {{
            color: #7f8c8d;
            font-size: 1.2em;
            margin-bottom: 40px;
            column-span: all;
        }}
        
        h2 {{
            color: #764ba2;
            font-size: 2em;
            margin-top: 50px;
            margin-bottom: 20px;
            padding-left: 15px;
            border-left: 5px solid #764ba2;
            column-span: all;
        }}
        
        h3 {{
            color: #667eea;
            font-size: 1.5em;
            margin-top: 30px;
            margin-bottom: 15px;
            break-after: avoid;
        }}
        
        .definition {{
            background: linear-gradient(135deg, #e8f4f8 0%, #d4e9f2 100%);
            border-left: 5px solid #3498db;
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            break-inside: avoid;
        }}
        
        .formula {{
            background: #f8f9fa;
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            border: 2px solid #e0e0e0;
            overflow-x: auto;
            break-inside: avoid;
        }}
        
        .example {{
            background: linear-gradient(135deg, #e8f8f5 0%, #d4f1e8 100%);
            border-left: 5px solid #1abc9c;
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            break-inside: avoid;
        }}
        
        .note {{
            background: linear-gradient(135deg, #fef5e7 0%, #fdebd0 100%);
            border-left: 5px solid #e67e22;
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            break-inside: avoid;
        }}
        
        .theorem {{
            background: linear-gradient(135deg, #fff9e6 0%, #fff3cc 100%);
            border-left: 5px solid #f39c12;
            padding: 20px;
            margin: 20px 0;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            break-inside: avoid;
        }}
        
        ul, ol {{
            margin-left: 30px;
            margin-bottom: 20px;
        }}
        
        li {{
            margin-bottom: 10px;
        }}
        
        strong {{
            color: #764ba2;
            font-weight: 600;
        }}
        
        code {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 3px 8px;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
        }}
        
        /* Responsive: single column on mobile */
        @media (max-width: 768px) {{
            .container {{
                column-count: 1;
                padding: 20px;
            }}
        }}
        
        @media print {{
            body {{
                background: white;
                padding: 0;
            }}
            .container {{
                box-shadow: none;
                padding: 20px;
                column-count: 1;
            }}
        }}
        
        .progress {{
            background: #e0e0e0;
            height: 8px;
            border-radius: 4px;
            margin: 20px 0;
            column-span: all;
        }}
        
        .progress-bar {{
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            height: 100%;
            border-radius: 4px;
            transition: width 0.3s ease;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{subject}</h1>
        <p class="subtitle">Comprehensive Interview Cheatsheet - 50 Key Topics</p>
        
        <!-- CONTENT_PLACEHOLDER -->
        
    </div>
</body>
</html>"""

    def save_html(self, html_content: str, subject: str, progress: int, total: int):
        """Save the current HTML (includes progress indicator)."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Add progress bar
        progress_percent = (progress / total) * 100
        progress_html = f"""
        <div class="progress">
            <div class="progress-bar" style="width: {progress_percent}%"></div>
        </div>
        <p style="text-align: center; color: #7f8c8d; column-span: all;">
            Progress: {progress}/{total} topics completed ({progress_percent:.1f}%)
        </p>
        """
        
        html_with_progress = html_content.replace(
            "<!-- CONTENT_PLACEHOLDER -->",
            progress_html + "\n\n<!-- CONTENT_PLACEHOLDER -->"
        )
        
        # Save main file
        main_file = self.output_dir / f"{subject.lower().replace(' ', '_')}_cheatsheet.html"
        main_file.write_text(html_with_progress, encoding='utf-8')
        
        # Save timestamped backup
        backup_file = self.output_dir / f"{subject.lower().replace(' ', '_')}_cheatsheet_{timestamp}.html"
        backup_file.write_text(html_with_progress, encoding='utf-8')
        
        print(f"✓ Saved: {main_file.name}")
        
        return main_file

    def generate_complete_cheatsheet(self, subject: str, target_roles: str = None):
        """
        Generate complete 50-topic cheatsheet.
        
        Args:
            subject: The subject to cover
            target_roles: Target interview roles (optional)
        """
        print("\n" + "="*70)
        print("AUTOMATED 50-TOPIC CHEATSHEET GENERATOR")
        print("="*70)
        print(f"\n📚 Subject: {subject}")
        
        # Step 1: Get 50 topics
        self.topics_list = self.get_50_topics(subject, target_roles)
        
        if not self.topics_list:
            print("\n❌ Failed to get topics list. Exiting.")
            return None
        
        print(f"\n📋 Got {len(self.topics_list)} topics:")
        for i, topic in enumerate(self.topics_list[:10], 1):
            print(f"   {i}. {topic}")
        if len(self.topics_list) > 10:
            print(f"   ... and {len(self.topics_list) - 10} more")
        
        # Confirm
        print(f"\n⚠️  This will generate {len(self.topics_list)} topics (may take 30-60 minutes)")
        response = input("Continue? (yes/no): ").strip().lower()
        if response != 'yes':
            print("Cancelled.")
            return None
        
        # Step 2: Create HTML template
        html_content = self.create_html_template(subject)
        
        # Step 3: Generate each topic
        print(f"\n🚀 Starting generation...")
        print(f"💡 Tip: You can press Ctrl+C to stop. Progress is saved after each topic!")
        
        try:
            for i, topic in enumerate(self.topics_list, 1):
                # Generate topic content
                topic_html = self.expand_topic(subject, i, topic)
                
                if topic_html:
                    # Insert into template
                    html_content = html_content.replace(
                        "<!-- CONTENT_PLACEHOLDER -->",
                        f"\n{topic_html}\n\n<!-- CONTENT_PLACEHOLDER -->"
                    )
                    
                    self.completed_topics.append(topic)
                    
                    # Save progress
                    output_file = self.save_html(html_content, subject, i, len(self.topics_list))
                    
                    print(f"✅ Completed {i}/{len(self.topics_list)} topics")
                    
                    # Brief pause to avoid rate limits
                    if i < len(self.topics_list):
                        time.sleep(2)
                else:
                    print(f"⚠️  Skipped topic {i} due to error")
        
        except KeyboardInterrupt:
            print(f"\n\n⏸️  Interrupted by user")
            print(f"✓ Saved {len(self.completed_topics)}/{len(self.topics_list)} topics")
            print(f"📁 File: {output_file}")
            return output_file
        
        # Final cleanup - remove placeholder
        html_content = html_content.replace("<!-- CONTENT_PLACEHOLDER -->", "")
        output_file = self.save_html(html_content, subject, len(self.topics_list), len(self.topics_list))
        
        print(f"\n🎉 COMPLETE!")
        print(f"✓ Generated all {len(self.topics_list)} topics")
        print(f"📁 Saved to: {output_file}")
        
        return output_file


def main():
    """Main entry point."""
    print("\n🚀 Automated 50-Topic Cheatsheet Generator")
    print("\n💡 This tool automatically generates comprehensive interview cheatsheets")
    print("   by creating 50 detailed topics with formulas, derivations, and concepts.")
    
    # Check for API keys
    mistral_key = os.environ.get("MISTRAL_API_KEY")
    claude_key = os.environ.get("ANTHROPIC_API_KEY")
    groq_key = os.environ.get("GROQ_API_KEY")
    
    if not mistral_key and not claude_key and not groq_key:
        print("\n⚠️  No API keys found!")
        print("\nSet at least one:")
        print("  $env:MISTRAL_API_KEY='your-key'  (FREE!)")
        print("  $env:ANTHROPIC_API_KEY='your-key'")
        print("  $env:GROQ_API_KEY='your-key'      (FREE!)")
        
        mistral_key = input("\nMistral key (or Enter to skip): ").strip()
        claude_key = input("Claude key (or Enter to skip): ").strip()
        groq_key = input("Groq key (or Enter to skip): ").strip()
        
        if not mistral_key and not claude_key and not groq_key:
            print("❌ At least one API key required!")
            return
    
    # Create generator
    try:
        generator = AutoCheatsheetGenerator(
            mistral_api_key=mistral_key,
            claude_api_key=claude_key,
            groq_api_key=groq_key
        )
    except Exception as e:
        print(f"❌ {e}")
        return
    
    # Get subject
    print("\n" + "="*70)
    subject = input("📚 Enter subject (e.g., 'Stochastic Calculus', 'Time Series Analysis'): ").strip()
    
    if not subject:
        print("❌ Subject required!")
        return
    
    # Optional: custom target roles
    print("\n💼 Target roles (or press Enter for default):")
    print("   Default: 'quantitative researcher interview at top hedge funds, AI tech companies and investment banks'")
    target_roles = input("Custom target: ").strip()
    
    # Generate!
    output_file = generator.generate_complete_cheatsheet(
        subject=subject,
        target_roles=target_roles if target_roles else None
    )
    
    if output_file:
        print(f"\n✅ Done! Open the file to view:")
        print(f"   {output_file.absolute()}")


if __name__ == "__main__":
    main()
