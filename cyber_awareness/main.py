#!/usr/bin/env python3
"""
Cybersecurity Awareness Myth Buster - CLI Training Tool
Educational cybersecurity awareness training based on 8 common myths.
"""

import json
import random
import sys
from pathlib import Path
from typing import Dict, List, Optional

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.prompt import Prompt, Confirm
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich.text import Text
    from rich import box
    HAS_RICH = True
except ImportError:
    HAS_RICH = False
    print("Warning: 'rich' library not installed. Install with: pip install rich")
    print("Continuing with basic output...\n")


class CyberAwarenessCLI:
    """Main CLI application for cybersecurity awareness training."""
    
    def __init__(self, scenarios_path: str = "scenarios.json"):
        self.console = Console() if HAS_RICH else None
        self.scenarios = self._load_scenarios(scenarios_path)
        self.results = {
            "myths_attempted": 0,
            "correct_answers": 0,
            "partial_answers": 0,
            "wrong_answers": 0,
            "category_scores": {},
            "detailed_results": []
        }
    
    def _load_scenarios(self, path: str) -> Dict:
        """Load scenarios from JSON file."""
        with open(path, 'r') as f:
            return json.load(f)
    
    def print_header(self):
        """Display application header."""
        if self.console:
            self.console.print()
            self.console.print(Panel.fit(
                "[bold cyan]🔐 Cybersecurity Awareness Myth Buster[/bold cyan]\n"
                "[dim]Learn to identify and counter common cybersecurity myths[/dim]",
                border_style="cyan"
            ))
        else:
            print("\n" + "="*60)
            print("🔐 Cybersecurity Awareness Myth Buster")
            print("Learn to identify and counter common cybersecurity myths")
            print("="*60 + "\n")
    
    def print_myth(self, myth: Dict):
        """Display a myth scenario."""
        if self.console:
            self.console.print()
            self.console.print(Panel(
                f"[bold yellow]MYTH: {myth['title']}[/bold yellow]\n\n"
                f"[cyan]Category: {myth['category'].replace('_', ' ').title()}[/cyan] | "
                f"[magenta]Difficulty: {myth['difficulty'].title()}[/magenta]",
                title=f"[{myth['id']}]",
                border_style="yellow"
            ))
            self.console.print(f"\n[bold]Scenario:[/bold]\n{myth['scenario']}\n")
            self.console.print(f"[bold]Question:[/bold] {myth['question']}\n")
        else:
            print(f"\n[{myth['id']}] MYTH: {myth['title']}")
            print(f"Category: {myth['category']} | Difficulty: {myth['difficulty']}")
            print(f"\nScenario:\n{myth['scenario']}\n")
            print(f"Question: {myth['question']}\n")
    
    def print_options(self, options: List[Dict]):
        """Display answer options."""
        if self.console:
            for opt in options:
                self.console.print(f"  [bold cyan]{opt['id']}[/bold cyan]. {opt['text']}")
        else:
            for opt in options:
                print(f"  {opt['id']}. {opt['text']}")
        print()
    
    def get_answer(self, options: List[Dict]) -> str:
        """Get user's answer choice."""
        valid_ids = [opt['id'].lower() for opt in options]
        
        if self.console:
            while True:
                answer = Prompt.ask(
                    "[bold green]Your answer[/bold green]",
                    choices=valid_ids,
                    show_choices=True
                )
                if answer.lower() in valid_ids:
                    return answer.upper()
        else:
            while True:
                answer = input("Your answer: ").strip().upper()
                if answer.lower() in valid_ids:
                    return answer
                print("Invalid choice. Please enter A, B, or C.")
    
    def evaluate_answer(self, answer: str, options: List[Dict]) -> Dict:
        """Evaluate the user's answer."""
        for opt in options:
            if opt['id'] == answer:
                return {
                    "is_correct": opt['is_correct'],
                    "explanation": opt['explanation'],
                    "points": 10 if opt['is_correct'] else 0
                }
        return {"is_correct": False, "explanation": "Invalid answer", "points": 0}
    
    def print_result(self, result: Dict, correct_option: Dict):
        """Display the result of an answer."""
        if self.console:
            if result['is_correct']:
                self.console.print(Panel(
                    f"[bold green]✅ Correct![/bold green]\n\n"
                    f"[cyan]Explanation:[/cyan] {result['explanation']}",
                    border_style="green"
                ))
            else:
                self.console.print(Panel(
                    f"[bold red]❌ Incorrect[/bold red]\n\n"
                    f"[cyan]Correct answer:[/bold cyan] {correct_option['id']}. {correct_option['text']}\n\n"
                    f"[cyan]Explanation:[/cyan] {result['explanation']}",
                    border_style="red"
                ))
        else:
            if result['is_correct']:
                print("✅ Correct!")
            else:
                print("❌ Incorrect")
                print(f"Correct answer: {correct_option['id']}. {correct_option['text']}")
            print(f"Explanation: {result['explanation']}\n")
    
    def print_learning_points(self, points: List[str]):
        """Display learning points for a myth."""
        if self.console:
            self.console.print("[bold]Learning Points:[/bold]")
            for point in points:
                self.console.print(f"  • [dim]{point}[/dim]")
        else:
            print("Learning Points:")
            for point in points:
                print(f"  • {point}")
        print()
    
    def run_myth(self, myth: Dict) -> Dict:
        """Run through a single myth scenario."""
        self.print_myth(myth)
        self.print_options(myth['options'])
        
        answer = self.get_answer(myth['options'])
        result = self.evaluate_answer(answer, myth['options'])
        
        # Find correct option for display
        correct_option = next(opt for opt in myth['options'] if opt['is_correct'])
        
        self.print_result(result, correct_option)
        self.print_learning_points(myth['learning_points'])
        
        return {
            "myth_id": myth['id'],
            "myth_title": myth['title'],
            "category": myth['category'],
            "answer": answer,
            "result": result
        }
    
    def print_summary(self):
        """Display final results summary."""
        results = self.results
        
        if self.console:
            self.console.print()
            self.console.print(Panel.fit(
                "[bold cyan]📊 RESULTS SUMMARY[/bold cyan]",
                border_style="cyan"
            ))
            
            # Stats table
            table = Table(title="Performance Metrics", box=box.ROUNDED)
            table.add_column("Metric", style="cyan")
            table.add_column("Value", style="green")
            
            table.add_row("Myths Attempted", str(results['myths_attempted']))
            table.add_row("Correct Answers", str(results['correct_answers']))
            table.add_row("Wrong Answers", str(results['wrong_answers']))
            table.add_row("Score", f"{results['correct_answers'] * 10}/{results['myths_attempted'] * 10}")
            
            self.console.print(table)
            
            # Category breakdown
            if results['category_scores']:
                self.console.print()
                cat_table = Table(title="Category Breakdown", box=box.ROUNDED)
                cat_table.add_column("Category", style="cyan")
                cat_table.add_column("Correct", style="green")
                cat_table.add_column("Total", style="yellow")
                cat_table.add_column("Percentage", style="magenta")
                
                for cat, scores in results['category_scores'].items():
                    percentage = (scores['correct'] / scores['total'] * 100) if scores['total'] > 0 else 0
                    cat_table.add_row(
                        cat.replace('_', ' ').title(),
                        str(scores['correct']),
                        str(scores['total']),
                        f"{percentage:.1f}%"
                    )
                
                self.console.print(cat_table)
            
            # Overall assessment
            self.console.print()
            if results['correct_answers'] >= 7:
                self.console.print(Panel(
                    "[bold green]🏆 EXCELLENT![/bold green]\n"
                    "You have strong cybersecurity awareness!",
                    border_style="green"
                ))
            elif results['correct_answers'] >= 5:
                self.console.print(Panel(
                    "[bold yellow]👍 GOOD![/bold yellow]\n"
                    "You have decent awareness but room for improvement.",
                    border_style="yellow"
                ))
            else:
                self.console.print(Panel(
                    "[bold red]📚 NEEDS IMPROVEMENT[/bold red]\n"
                    "Consider reviewing cybersecurity basics.",
                    border_style="red"
                ))
        else:
            print("\n" + "="*60)
            print("📊 RESULTS SUMMARY")
            print("="*60)
            print(f"Myths Attempted: {results['myths_attempted']}")
            print(f"Correct Answers: {results['correct_answers']}")
            print(f"Wrong Answers: {results['wrong_answers']}")
            print(f"Score: {results['correct_answers'] * 10}/{results['myths_attempted'] * 10}")
            print("="*60)
    
    def run(self, shuffle: bool = True):
        """Main application loop."""
        self.print_header()
        
        # Get myths to present
        myths = self.scenarios['myths'].copy()
        if shuffle:
            random.shuffle(myths)
        
        # Run through each myth
        for myth in myths:
            result = self.run_myth(myth)
            
            # Update results
            self.results['myths_attempted'] += 1
            if result['result']['is_correct']:
                self.results['correct_answers'] += 1
            else:
                self.results['wrong_answers'] += 1
            
            # Update category scores
            category = result['category']
            if category not in self.results['category_scores']:
                self.results['category_scores'][category] = {"correct": 0, "total": 0}
            self.results['category_scores'][category]['total'] += 1
            if result['result']['is_correct']:
                self.results['category_scores'][category]['correct'] += 1
            
            self.results['detailed_results'].append(result)
            
            # Ask to continue
            if self.console:
                if not Confirm.ask("\n[bold]Ready for next myth?[/bold]", default=True):
                    break
            else:
                response = input("\nReady for next myth? (y/n): ").strip().lower()
                if response != 'y':
                    break
        
        self.print_summary()
        return self.results


def main():
    """Entry point for the CLI tool."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Cybersecurity Awareness Myth Buster - CLI Training Tool"
    )
    parser.add_argument(
        "--scenarios",
        default="scenarios.json",
        help="Path to scenarios JSON file (default: scenarios.json)"
    )
    parser.add_argument(
        "--no-shuffle",
        action="store_true",
        help="Don't shuffle myth order"
    )
    parser.add_argument(
        "--myth",
        type=str,
        help="Run specific myth by ID (e.g., MYTH-001)"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run in demo mode (auto-answer all questions correctly)"
    )
    
    args = parser.parse_args()
    
    cli = CyberAwarenessCLI(args.scenarios)
    
    if args.myth:
        # Run specific myth
        myth = next(
            (m for m in cli.scenarios['myths'] if m['id'] == args.myth),
            None
        )
        if not myth:
            print(f"Error: Myth {args.myth} not found")
            sys.exit(1)
        result = cli.run_myth(myth)
        print(f"\nResult: {'Correct' if result['result']['is_correct'] else 'Incorrect'}")
    elif args.demo:
        # Demo mode - auto-answer all correctly
        for myth in cli.scenarios['myths']:
            correct_option = next(opt for opt in myth['options'] if opt['is_correct'])
            cli.print_myth(myth)
            cli.print_options(myth['options'])
            result = cli.evaluate_answer(correct_option['id'], myth['options'])
            cli.print_result(result, correct_option)
            cli.print_learning_points(myth['learning_points'])
            cli.results['myths_attempted'] += 1
            cli.results['correct_answers'] += 1
            category = myth['category']
            if category not in cli.results['category_scores']:
                cli.results['category_scores'][category] = {"correct": 0, "total": 0}
            cli.results['category_scores'][category]['total'] += 1
            cli.results['category_scores'][category]['correct'] += 1
            cli.results['detailed_results'].append({
                "myth_id": myth['id'],
                "myth_title": myth['title'],
                "category": category,
                "answer": correct_option['id'],
                "result": result
            })
        cli.print_summary()
    else:
        # Run full training
        cli.run(shuffle=not args.no_shuffle)


if __name__ == "__main__":
    main()
