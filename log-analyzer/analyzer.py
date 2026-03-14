#!/usr/bin/env python3
"""
Log Analyzer - AI-powered log analysis
"""

import json
import re
from pathlib import Path
from datetime import datetime
from collections import Counter

class LogAnalyzer:
    """Analyze log files for errors and patterns"""
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.patterns = {
            "error": re.compile(r'error|ERROR|failed|Failed|5\d{2}', re.I),
            "warning": re.compile(r'warning|WARN|4\d{2}', re.I),
            "critical": re.compile(r'critical|CRITICAL|panic|PANIC', re.I)
        }
    
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {}
    
    def analyze(self, file_path: str) -> dict:
        """Analyze log file"""
        results = {
            "file": file_path,
            "lines": 0,
            "errors": [],
            "warnings": [],
            "critical": [],
            "patterns": Counter(),
            "timestamps": []
        }
        
        try:
            with open(file_path, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    results["lines"] += 1
                    
                    # Check patterns
                    if self.patterns["critical"].search(line):
                        results["critical"].append({
                            "line": line_num,
                            "text": line.strip()[:200]
                        })
                    elif self.patterns["error"].search(line):
                        results["errors"].append({
                            "line": line_num,
                            "text": line.strip()[:200]
                        })
                    elif self.patterns["warning"].search(line):
                        results["warnings"].append({
                            "line": line_num,
                            "text": line.strip()[:200]
                        })
        except Exception as e:
            results["error"] = str(e)
        
        return results
    
    def find_patterns(self, results: dict) -> list:
        """Find common patterns in errors"""
        patterns = []
        
        for err in results.get("errors", [])[:50]:  # Check first 50
            # Extract common error types
            if "timeout" in err["text"].lower():
                patterns.append("timeout")
            elif "connection" in err["text"].lower():
                patterns.append("connection")
            elif "ssl" in err["text"].lower():
                patterns.append("ssl")
        
        return Counter(patterns).most_common(5)
    
    def get_insights(self, results: dict) -> list:
        """Get AI-like insights"""
        insights = []
        
        error_rate = len(results["errors"]) / results["lines"] * 100 if results["lines"] > 0 else 0
        
        if error_rate > 5:
            insights.append("⚠️ High error rate detected (>5%)")
        elif error_rate > 1:
            insights.append("⚠️ Elevated error rate (>1%)")
        
        if len(results["critical"]) > 0:
            insights.append("🔴 Critical errors found - investigate immediately")
        
        # Pattern-based insights
        patterns = self.find_patterns(results)
        for pattern, count in patterns:
            if pattern == "timeout":
                insights.append("💡 Multiple timeouts - check upstream services")
            elif pattern == "connection":
                insights.append("💡 Connection issues - check network/firewall")
            elif pattern == "ssl":
                insights.append("💡 SSL errors - check certificate validity")
        
        return insights
    
    def generate_report(self, results: dict) -> str:
        """Generate human-readable report"""
        report = f"""
📋 Log Analysis Report

File: {results['file']}
Lines: {results['lines']:,}

🔍 Errors Found: {len(results['errors'])} ({len(results['errors'])/results['lines']*100:.2f}%)
⚠️ Warnings: {len(results['warnings'])} ({len(results['warnings'])/results['lines']*100:.2f}%)
🔴 Critical: {len(results['critical'])}

"""
        
        insights = self.get_insights(results)
        if insights:
            report += "💡 Insights:\n"
            for insight in insights:
                report += f"  {insight}\n"
        
        if results["errors"]:
            report += "\nTop Errors:\n"
            for err in results["errors"][:5]:
                report += f"  Line {err['line']}: {err['text'][:100]}...\n"
        
        return report


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Log Analyzer")
    parser.add_argument("--file", required=True, help="Log file to analyze")
    parser.add_argument("--pattern", help="Search pattern")
    parser.add_argument("--from", dest="from_time", help="Start time")
    parser.add_argument("--to", help="End time")
    
    args = parser.parse_args()
    
    analyzer = LogAnalyzer()
    results = analyzer.analyze(args.file)
    print(analyzer.generate_report(results))


if __name__ == "__main__":
    main()