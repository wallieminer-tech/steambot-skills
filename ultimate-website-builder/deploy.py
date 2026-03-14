#!/usr/bin/env python3
"""
Ultimate Website Builder - Deployment Module
Deploy to Vercel, Netlify, GitHub Pages, or custom servers
"""

import json
import subprocess
from pathlib import Path
from typing import Dict, List, Optional

class Deployer:
    """Deploy websites to various platforms"""
    
    PLATFORMS = ["vercel", "netlify", "github-pages", "custom"]
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
    
    def deploy(self, platform: str) -> dict:
        """Deploy to specified platform"""
        if platform == "vercel":
            return self._deploy_vercel()
        elif platform == "netlify":
            return self._deploy_netlify()
        elif platform == "github-pages":
            return self._deploy_github_pages()
        else:
            return self._deploy_custom()
    
    def _deploy_vercel(self) -> dict:
        """Deploy to Vercel"""
        commands = [
            "npm install -g vercel",
            "cd {path} && vercel --prod"
        ]
        return self._run_commands(commands)
    
    def _deploy_netlify(self) -> dict:
        """Deploy to Netlify"""
        commands = [
            "npm install -g netlify-cli",
            "cd {path} && npm run build",
            "cd {path} && netlify deploy --prod"
        ]
        return self._run_commands(commands)
    
    def _deploy_github_pages(self) -> dict:
        """Deploy to GitHub Pages"""
        commands = [
            "cd {path} && npm run build",
            "cd {path} && git init",
            "cd {path} && git add .",
            "cd {path} && git commit -m 'Deploy'",
            "cd {path} && git push origin gh-pages"
        ]
        return self._run_commands(commands)
    
    def _deploy_custom(self) -> dict:
        """Deploy to custom server via SSH"""
        return {
            "status": "manual",
            "message": "Use: scp -r {path} user@server:/var/www/html/"
        }
    
    def _run_commands(self, commands: List[str]) -> dict:
        """Run deployment commands"""
        results = []
        for cmd in commands:
            cmd_formatted = cmd.format(path=self.project_path)
            try:
                result = subprocess.run(
                    cmd_formatted,
                    shell=True,
                    capture_output=True,
                    text=True
                )
                results.append({
                    "command": cmd_formatted,
                    "success": result.returncode == 0,
                    "output": result.stdout or result.stderr
                })
            except Exception as e:
                results.append({
                    "command": cmd_formatted,
                    "success": False,
                    "error": str(e)
                })
        
        return {
            "status": "success" if all(r["success"] for r in results) else "failed",
            "results": results
        }