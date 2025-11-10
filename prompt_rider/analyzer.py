"""Intent and domain analysis for user prompts."""

import re
from typing import Dict, List, Tuple
from .config import Domain


class PromptAnalyzer:
    """Analyzes user input to identify domain and intent."""

    # Keywords for domain detection
    PROGRAMMING_KEYWORDS = [
        "code", "function", "class", "debug", "error", "bug", "api", "endpoint",
        "database", "sql", "query", "algorithm", "data structure", "test", "unit test",
        "integration", "deployment", "docker", "kubernetes", "git", "repository",
        "frontend", "backend", "framework", "library", "package", "dependency",
        "typescript", "javascript", "python", "java", "c++", "rust", "go",
        "react", "vue", "angular", "django", "flask", "spring", "node",
        "architecture", "design pattern", "refactor", "optimize", "performance",
        "security", "authentication", "authorization", "encryption", "api key",
        "compile", "runtime", "syntax", "semantics", "variable", "method"
    ]

    DATA_ANALYSIS_KEYWORDS = [
        "data", "analysis", "analytics", "dataset", "dataframe", "csv", "excel",
        "pandas", "numpy", "visualization", "chart", "graph", "plot", "dashboard",
        "metrics", "kpi", "report", "reporting", "business intelligence", "bi",
        "forecast", "prediction", "trend", "statistics", "statistical",
        "regression", "classification", "clustering", "machine learning", "ml",
        "model", "training", "accuracy", "precision", "recall", "f1 score",
        "sales", "revenue", "profit", "customer", "market", "segment",
        "pivot table", "aggregation", "group by", "summary", "insights",
        "correlation", "distribution", "outlier", "missing values", "clean data"
    ]

    # Intent patterns
    INTENT_PATTERNS = {
        "code_generation": [
            r"write.*code", r"create.*function", r"generate.*script",
            r"implement.*feature", r"build.*application", r"develop.*tool"
        ],
        "debugging": [
            r"debug", r"fix.*bug", r"error.*handling", r"why.*not.*work",
            r"troubleshoot", r"resolve.*issue"
        ],
        "explanation": [
            r"explain", r"how.*work", r"what.*is", r"understand",
            r"describe", r"clarify"
        ],
        "optimization": [
            r"optimize", r"improve.*performance", r"make.*faster",
            r"reduce.*time", r"efficiency"
        ],
        "review": [
            r"review.*code", r"feedback", r"best practice",
            r"code quality", r"refactor"
        ],
        "data_processing": [
            r"process.*data", r"clean.*data", r"transform.*data",
            r"prepare.*data", r"etl"
        ],
        "analysis": [
            r"analyze", r"analysis", r"insights", r"pattern",
            r"trend", r"correlation"
        ],
        "visualization": [
            r"visualize", r"plot", r"chart", r"graph", r"dashboard"
        ],
        "reporting": [
            r"report", r"summary", r"summarize", r"aggregate"
        ]
    }

    def analyze(self, user_input: str) -> Dict:
        """
        Analyze user input to determine domain and intent.

        Args:
            user_input: Raw user input text

        Returns:
            Dictionary with domain, intent, confidence, and keywords
        """
        user_input_lower = user_input.lower()

        # Detect domain
        domain, domain_confidence = self._detect_domain(user_input_lower)

        # Detect intent
        intent, intent_confidence = self._detect_intent(user_input_lower)

        # Extract key concepts
        keywords = self._extract_keywords(user_input_lower, domain)

        return {
            "domain": domain,
            "domain_confidence": domain_confidence,
            "intent": intent,
            "intent_confidence": intent_confidence,
            "keywords": keywords,
            "input_length": len(user_input),
            "word_count": len(user_input.split())
        }

    def _detect_domain(self, text: str) -> Tuple[str, float]:
        """Detect the domain of the prompt."""
        prog_count = sum(1 for keyword in self.PROGRAMMING_KEYWORDS if keyword in text)
        data_count = sum(1 for keyword in self.DATA_ANALYSIS_KEYWORDS if keyword in text)

        total_keywords = len(self.PROGRAMMING_KEYWORDS) + len(self.DATA_ANALYSIS_KEYWORDS)

        if prog_count > data_count and prog_count > 0:
            confidence = min(prog_count / 5.0, 1.0)  # Normalize confidence
            return Domain.PROGRAMMING, confidence
        elif data_count > prog_count and data_count > 0:
            confidence = min(data_count / 5.0, 1.0)
            return Domain.DATA_ANALYSIS, confidence
        else:
            # Default to general if no strong signals
            return Domain.GENERAL, 0.3

    def _detect_intent(self, text: str) -> Tuple[str, float]:
        """Detect the user's intent from the prompt."""
        intent_scores = {}

        for intent, patterns in self.INTENT_PATTERNS.items():
            score = 0
            for pattern in patterns:
                if re.search(pattern, text):
                    score += 1
            if score > 0:
                intent_scores[intent] = score

        if not intent_scores:
            return "general", 0.3

        # Get intent with highest score
        best_intent = max(intent_scores, key=intent_scores.get)
        confidence = min(intent_scores[best_intent] / 2.0, 1.0)

        return best_intent, confidence

    def _extract_keywords(self, text: str, domain: str) -> List[str]:
        """Extract relevant keywords based on domain."""
        keywords = []

        if domain == Domain.PROGRAMMING:
            keyword_list = self.PROGRAMMING_KEYWORDS
        elif domain == Domain.DATA_ANALYSIS:
            keyword_list = self.DATA_ANALYSIS_KEYWORDS
        else:
            keyword_list = self.PROGRAMMING_KEYWORDS + self.DATA_ANALYSIS_KEYWORDS

        for keyword in keyword_list:
            if keyword in text:
                keywords.append(keyword)

        return keywords[:10]  # Return top 10 keywords

    def get_analysis_summary(self, analysis: Dict) -> str:
        """Generate a human-readable summary of the analysis."""
        domain_name = Domain.get_display_name(analysis["domain"])

        summary = f"Domain: {domain_name} ({analysis['domain_confidence']:.0%} confidence)\n"
        summary += f"Intent: {analysis['intent'].replace('_', ' ').title()} "
        summary += f"({analysis['intent_confidence']:.0%} confidence)\n"

        if analysis["keywords"]:
            summary += f"Key concepts: {', '.join(analysis['keywords'][:5])}"

        return summary
