#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
neon-git - Colorful git log with neon effects
"""

import subprocess
import sys
import argparse
import os
from datetime import datetime

# Colors
GREEN = '\033[92m'
RED = '\033[91m'
CYAN = '\033[96m'
MAGENTA = '\033[95m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
WHITE = '\033[97m'
BOLD = '\033[1m'
RESET = '\033[0m'

# Neon colors
NEON_GREEN = '\033[38;2;57;255;57m'
NEON_PINK = '\033[38;2;255;20;147m'
NEON_CYAN = '\033[38;2;0;255;255m'
NEON_YELLOW = '\033[38;2;255;255;0m'


class NeonGit:
    def __init__(self):
        self.args = None
    
    def run(self, args):
        self.args = args
        commits = self.get_commits()
        self.print_commits(commits)
    
    def get_commits(self):
        """Get git commits"""
        cmd = ['git', 'log', '--oneline']
        
        if self.args.count:
            cmd.extend(['-' + str(self.args.count)])
        else:
            cmd.append('-20')
        
        if self.args.author:
            cmd.extend(['--author', self.args.author])
        
        if self.args.since:
            cmd.extend(['--since', self.args.since])
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout.strip().split('\n') if result.stdout else []
    
    def parse_commit(self, line):
        """Parse commit line"""
        if not line.strip():
            return None
        
        parts = line.split(' ', 1)
        commit_hash = parts[0] if parts else ''
        message = parts[1] if len(parts) > 1 else ''
        
        # Get commit date
        date_result = subprocess.run(
            ['git', 'log', '-1', '--format=%cd', commit_hash],
            capture_output=True, text=True
        )
        date = date_result.stdout.strip() if date_result.stdout else ''
        
        return {
            'hash': commit_hash,
            'message': message,
            'date': date
        }
    
    def get_commit_type(self, message):
        """Get commit type"""
        types = {
            'feat': (NEON_CYAN, '✨'),
            'fix': (NEON_PINK, '🐛'),
            'docs': (YELLOW, '📖'),
            'style': (CYAN, '💄'),
            'refactor': (MAGENTA, '♻️'),
            'test': (GREEN, '🧪'),
            'chore': (WHITE, '🔧'),
            'perf': (NEON_GREEN, '⚡'),
            'build': (RED, '📦'),
        }
        
        for commit_type, (color, emoji) in types.items():
            if message.startswith(commit_type):
                return color, emoji
        
        return WHITE, '●'
    
    def print_commits(self, commits):
        """Print commits with neon colors"""
        print(f"\n{NEON_YELLOW}✨ neon-git ✨{RESET}")
        print(f"{NEON_PINK}{'━' * 50}{RESET}\n")
        
        for line in commits:
            if not line.strip():
                continue
            
            commit = self.parse_commit(line)
            if not commit:
                continue
            
            color, emoji = self.get_commit_type(commit['message'])
            
            print(f"{color}{emoji} {BOLD}{commit['message']}{RESET}")
            print(f"  {WHITE}{commit['hash'][:7]} {CYAN}{commit['date']}{RESET}\n")
        
        print(f"{NEON_PINK}{'━' * 50}{RESET}\n")


def main():
    parser = argparse.ArgumentParser(description='neon-git - Colorful git log')
    parser.add_argument('-n', '--count', type=int, help='Number of commits')
    parser.add_argument('--oneline', action='store_true', help='One line format')
    parser.add_argument('--graph', action='store_true', help='Show branch graph')
    parser.add_argument('--author', type=str, help='Filter by author')
    parser.add_argument('--since', type=str, help='Since date')
    
    args = parser.parse_args()
    
    neon = NeonGit()
    neon.run(args)


if __name__ == '__main__':
    main()
