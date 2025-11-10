# Prompt Rider - Example Usage

This document provides detailed examples of using Prompt Rider for various scenarios.

## Example 1: Quick Code Generation Prompt

**Input:**
```bash
prompt-rider optimize "write a function to parse JSON"
```

**What happens:**
1. Detects domain: Programming & Development
2. Analyzes intent: Code generation
3. Optimizes the prompt with:
   - Language specification
   - Error handling requirements
   - Input/output format
   - Edge cases consideration

**Output Example:**
```
Create a Python function that parses JSON data with the following requirements:

Function Specifications:
- Name: parse_json_data
- Input: Either a JSON string or a file path to a JSON file
- Output: Parsed Python dictionary or list

Requirements:
1. Handle both string input and file path input
2. Include comprehensive error handling for:
   - Invalid JSON syntax
   - File not found errors
   - Empty or null input
   - Malformed JSON structures

3. Add type hints for better code clarity
4. Include a docstring explaining parameters and return values
5. Handle edge cases:
   - Empty files
   - Very large JSON files
   - Nested JSON structures

Example usage:
```python
# From string
data = parse_json_data('{"key": "value"}')

# From file
data = parse_json_data('/path/to/file.json')
```

Please provide production-ready code with proper error messages.
```

## Example 2: Interactive Data Analysis Prompt

**Input:**
```bash
prompt-rider optimize --interactive
> analyze customer purchase patterns
```

**Interactive Questions:**
```
What format is your data in? [CSV]: CSV
What's the main objective of your analysis? > identify buying trends and predict future purchases
Are you using specific tools/libraries? [y/N]: y
Which ones? > pandas, scikit-learn
Do you need visualizations? [y/N]: y
What type? > time series charts and correlation heatmaps
Who is the target audience? [Technical team]: Business stakeholders
Are there specific metrics or KPIs to track? [y/N]: y
Which ones? > customer lifetime value, purchase frequency, average order value
```

**Optimized Output:**
```
Analyze customer purchase patterns in the provided CSV dataset to identify buying trends and predict future purchases.

Context:
- Data format: CSV file with customer purchase history
- Analysis tools: pandas for data manipulation, scikit-learn for predictive modeling
- Target audience: Business stakeholders (requires clear, non-technical explanations)

Objectives:
1. Identify and describe key buying trends over time
2. Build a predictive model for future customer purchases
3. Track and analyze the following KPIs:
   - Customer Lifetime Value (CLV)
   - Purchase Frequency
   - Average Order Value (AOV)

Data Analysis Requirements:
1. Data Exploration:
   - Load and inspect the CSV data
   - Check for missing values and outliers
   - Understand data distributions and patterns

2. Trend Analysis:
   - Analyze purchase patterns over time
   - Identify seasonal trends
   - Segment customers by purchase behavior
   - Calculate correlation between different variables

3. Predictive Modeling:
   - Prepare features for modeling
   - Build and train a predictive model for future purchases
   - Validate model performance
   - Interpret model results in business terms

4. Visualizations (for business stakeholders):
   - Time series charts showing purchase trends over time
   - Correlation heatmaps showing relationships between variables
   - KPI dashboards with clear metrics
   - Customer segmentation visualizations

5. Deliverables:
   - Executive summary with key findings in plain language
   - Detailed technical analysis with code
   - Actionable recommendations for business strategy
   - Predictions with confidence intervals

Please provide:
- Well-documented Python code using pandas and scikit-learn
- Clear visualizations with proper labels and titles
- Business-friendly interpretation of all technical findings
- Specific recommendations based on the analysis
```

## Example 3: Debugging Assistance

**Input:**
```bash
prompt-rider optimize "my React app crashes when I click the submit button"
```

**Optimized Output:**
```
Debug a React application that crashes when the submit button is clicked.

Problem Statement:
A React application is crashing specifically when users click the submit button. Need to identify the root cause and implement a fix.

Debugging Requirements:

1. Error Investigation:
   - Describe the specific error message(s) appearing in the browser console
   - Identify the component(s) where the crash occurs
   - Determine if the crash is consistent or intermittent

2. Component Analysis:
   - Review the submit button's onClick handler
   - Examine the form submission logic
   - Check state management related to form data
   - Verify event handler bindings

3. Common Issues to Check:
   - Undefined or null values being accessed
   - Async operations not properly handled
   - Missing error boundaries
   - State updates on unmounted components
   - Improper form validation
   - API call failures

4. Code Context Needed:
   - The component containing the submit button
   - Form state management code
   - Submit handler function
   - Any API integration code
   - Error logs from the console

5. Expected Solution:
   - Root cause analysis
   - Step-by-step fix implementation
   - Prevention of similar issues
   - Error handling improvements
   - Testing recommendations

Please provide the relevant code snippets (component code, event handlers, etc.) so I can identify the exact cause of the crash and suggest a comprehensive solution.
```

## Example 4: Architecture Design

**Input:**
```bash
prompt-rider optimize "design a microservices architecture for e-commerce" --domain programming
```

**Optimized Output:**
```
Design a comprehensive microservices architecture for an e-commerce platform.

Project Overview:
Design a scalable, maintainable microservices-based architecture for a modern e-commerce application.

Architecture Requirements:

1. Core Microservices to Design:
   - User Service (authentication, profiles, preferences)
   - Product Catalog Service (product information, inventory)
   - Shopping Cart Service (cart management, session handling)
   - Order Service (order processing, order history)
   - Payment Service (payment processing, transaction management)
   - Shipping Service (shipping calculation, tracking)
   - Notification Service (emails, SMS, push notifications)

2. Technical Specifications:
   - Communication patterns (REST APIs, message queues, event-driven)
   - Data storage strategies (database per service, data consistency)
   - Service discovery and registration
   - Load balancing approach
   - API gateway design
   - Authentication and authorization (JWT, OAuth2)

3. Scalability Considerations:
   - Horizontal scaling strategies
   - Caching mechanisms (Redis, CDN)
   - Database optimization (read replicas, sharding)
   - Async processing for heavy operations
   - Rate limiting and throttling

4. Reliability and Resilience:
   - Circuit breaker patterns
   - Retry mechanisms
   - Fallback strategies
   - Health checks and monitoring
   - Graceful degradation

5. DevOps and Deployment:
   - Containerization (Docker)
   - Orchestration (Kubernetes)
   - CI/CD pipeline design
   - Logging and monitoring (ELK stack, Prometheus, Grafana)
   - Distributed tracing

6. Security:
   - Service-to-service authentication
   - Data encryption (in transit and at rest)
   - Secret management
   - API security best practices
   - Compliance considerations (PCI DSS for payments)

7. Deliverables:
   - High-level architecture diagram
   - Service interaction flows
   - Data flow diagrams
   - Technology stack recommendations
   - Deployment topology
   - Scaling strategies
   - Risk mitigation plans

Please provide:
- Detailed architecture documentation
- Justification for design decisions
- Trade-offs and alternatives considered
- Implementation roadmap
- Best practices and patterns to follow
```

## Example 5: Business Reporting

**Input:**
```bash
prompt-rider optimize "create quarterly sales report" --domain data_analysis
```

**Optimized Output:**
```
Create a comprehensive quarterly sales report for business stakeholders.

Report Overview:
Develop a detailed quarterly sales performance report that provides actionable insights for business decision-making.

Report Structure:

1. Executive Summary:
   - Overall sales performance vs. targets
   - Key achievements and challenges
   - Critical metrics at a glance
   - Top 3 recommendations

2. Sales Performance Analysis:
   - Total revenue for the quarter
   - Revenue by product category
   - Revenue by region/territory
   - Month-over-month growth trends
   - Year-over-year comparisons
   - Performance against quarterly targets

3. Key Performance Indicators (KPIs):
   - Total Sales Revenue
   - Average Deal Size
   - Sales Growth Rate
   - Customer Acquisition Cost (CAC)
   - Customer Lifetime Value (CLV)
   - Sales Conversion Rate
   - Win/Loss Ratio

4. Customer Insights:
   - New customers acquired
   - Customer retention rate
   - Customer churn analysis
   - Top customers by revenue
   - Customer segment performance

5. Product Performance:
   - Best-performing products
   - Underperforming products
   - Product mix analysis
   - Inventory turnover

6. Geographic Analysis:
   - Sales by region/country
   - Market penetration rates
   - Regional growth opportunities

7. Sales Team Performance:
   - Individual sales rep performance
   - Team quotas vs. actual
   - Top performers recognition

8. Visualizations Required:
   - Revenue trend line charts
   - Comparison bar charts (actual vs. target)
   - Geographic heat maps
   - Product performance pie charts
   - Customer segment breakdowns

9. Insights and Recommendations:
   - Trends identified
   - Opportunities for growth
   - Areas requiring attention
   - Actionable next steps
   - Strategic recommendations

10. Data Requirements:
    - Sales transaction data
    - Customer data
    - Product data
    - Target/quota data
    - Historical comparison data

Please provide the report in a business-friendly format with:
- Clear, concise language suitable for executives
- Professional visualizations
- Data-driven insights
- Specific, actionable recommendations
- Executive summary suitable for C-level presentation
```

## Example 6: Using Saved Prompts

```bash
# Save a prompt during creation
prompt-rider optimize "build authentication system" --format md

# List all saved prompts
prompt-rider list

# View a specific saved prompt
prompt-rider show saved_prompts/programming/build_authentication_system_20241110_143022.md

# Use a saved prompt by copying its content
# (Great for recurring tasks!)
```

## Tips for Effective Usage

### 1. Start with Interactive Mode
For your first few prompts or complex tasks, use interactive mode:
```bash
prompt-rider optimize --interactive
```

### 2. Build a Library
Save well-optimized prompts and reuse them:
```bash
# Create and save
prompt-rider optimize "your task" --format md

# Later, view and copy
prompt-rider show saved_prompts/domain/your_task.md
```

### 3. Domain Specification
If the auto-detection is wrong, specify the domain:
```bash
prompt-rider optimize "your task" --domain programming
```

### 4. Iterate with Feedback
In interactive mode, use the feedback loop to refine:
```
Are you satisfied with this optimized prompt? [Y/n]: n
What would you like to improve? > Add more examples and edge cases
```

### 5. Different Formats for Different Uses
- `--format md`: Best for documentation and readability
- `--format txt`: Simple, clean text
- `--format json`: For programmatic access or integration

## Common Use Cases

1. **Code Generation**: Quick optimization for coding tasks
2. **Debugging Help**: Structure debugging requests effectively
3. **Data Analysis**: Create comprehensive analysis prompts
4. **Learning**: Optimize educational and explanatory prompts
5. **Business Reports**: Structure business intelligence requests
6. **API Documentation**: Create clear API usage prompts
7. **Testing Strategies**: Develop comprehensive testing prompts

## Next Steps

- Explore different domains and contexts
- Build your personal library of optimized prompts
- Share successful prompts with your team
- Integrate into your daily workflow with LLMs
