from datetime import date, datetime, timedelta
from typing import List

from models.roadmap_models import Roadmap, RoadmapPhase, RoadmapTask


# Suggested resources/courses for specific phase topics
PHASE_RESOURCES = {
    # Python/Programming
    "Python Fundamentals": "Codecademy Python Course, freeCodeCamp Python Tutorial, Real Python",
    "Control Flow & Functions": "DataCamp Python Functions, Real Python Functions & Methods",
    "Object-Oriented Programming": "DataCamp OOP in Python, Pluralsight Object-Oriented Python",
    "APIs and Modules": "RealPython API Requests, Udemy REST APIs with Python",
    "Working with Libraries": "NumPy Documentation & Tutorials, Pandas Documentation, SciPy Tutorials",
    
    # Data & Mathematics
    "Mathematics": "Khan Academy Statistics, 3Blue1Brown Linear Algebra Essence, MIT OpenCourseWare Calculus",
    "Statistics Basics": "Khan Academy Statistics, Coursera Statistics for Data Analysis",
    "Probability Concepts": "Khan Academy Probability, MIT OpenCourseWare Probability",
    "Linear Algebra": "3Blue1Brown Essence of Linear Algebra, MIT OpenCourseWare Linear Algebra",
    "Calculus for Machine Learning": "Khan Academy Calculus, MIT OpenCourseWare Calculus",
    
    # Data Science & ML
    "Data Structures & Algorithms": "LeetCode, HackerRank, AlgoExpert, Udemy Data Structures & Algorithms",
    "Supervised Learning": "Andrew Ng Machine Learning Course, Fast.ai Practical Deep Learning",
    "Unsupervised Learning": "DataCamp Clustering Methods, Coursera Unsupervised Learning",
    "Deep Learning Basics": "Fast.ai Practical Deep Learning, TensorFlow Official Tutorials",
    "Deep Learning Advanced": "Stanford CS231N, TensorFlow Advanced Tutorials",
    
    # Web Development
    "HTML & CSS Basics": "freeCodeCamp Responsive Web Design, Codecademy HTML & CSS",
    "JavaScript Fundamentals": "freeCodeCamp JavaScript, Codecademy JavaScript",
    "Frontend Frameworks": "freeCodeCamp React, Vue.js Official Guide, Angular Documentation",
    "Backend Development": "Django Official Tutorial, Flask Mega-Tutorial, FastAPI Documentation",
    "Database & SQL": "Khan Academy SQL, freeCodeCamp SQL, SQLZoo Interactive SQL",
    
    # DevOps & Cloud
    "Linux Fundamentals": "freeCodeCamp Linux Basics, Linux Academy Linux Essentials",
    "Docker & Containerization": "Docker Official Documentation, freeCodeCamp Docker Course",
    "Kubernetes Basics": "Kubernetes Official Tutorial, Linux Academy Kubernetes Course",
    "CI/CD Pipelines": "GitHub Actions Documentation, GitLab CI/CD Guide",
    "Cloud Platforms": "AWS Free Tier Documentation, Google Cloud Skills Boost, Azure Learn",
    
    # Product Management
    "Product Foundations": "Reforge Product Strategy, Maven Analytics Product Management",
    "Customer Research": "User Research Best Practices, Nielsen Norman UX Research",
    "Market Analysis": "Porter's Five Forces, Clayton Christensen Books",
    "Roadmap Planning": "Roadmunk Templates, Aha! Roadmap Guides",
    
    # Marketing
    "Marketing Foundations": "HubSpot Academy, Coursera Digital Marketing Specialization",
    "Brand Positioning": "Seth Godin's Content, Al Ries Positioning",
    "Content Planning": "Content Marketing Institute, HubSpot Content Strategy",
    "Social Media Campaigns": "Hootsuite Academy, Facebook Blueprint",
    "Marketing Analytics": "Google Analytics Academy, Coursera Marketing Analytics",
    
    # Content Creation
    "Audience Definition": "Skillshare Creator Strategies, Podcast: The Creator Economy",
    "Content Strategy": "Content Marketing Institute, David Perell Essays",
    "Storytelling Techniques": "MasterClass Storytelling, Pixar's Storytelling Tips",
    "Video Production": "freeCodeCamp Video Production, YouTube Creator Academy",
    "SEO Basics": "Google Search Central Guide, Moz SEO Academy",
    
    # Finance
    "Financial Statements": "Khan Academy Finance, CFA Level 1 Prep",
    "Ratio Analysis": "Coursera Investment & Finance, Investopedia Guides",
    "Excel Modeling": "Chandoo Excel Tutorials, Financial Modeling Institute",
    "Forecasting Techniques": "DataCamp Time Series Forecasting, Udacity Predictive Analytics",
    
    # HR & Leadership
    "HR Policies": "SHRM Certification Prep, HR.com Online Learning",
    "Recruitment Basics": "LinkedIn Talent Solutions Academy, Indeed Hiring Resources",
    "Leadership Storytelling": "Toastmasters, MasterClass Leadership",
    "Performance Management": "Gallup StrengthsFinder, Harvard ManageMentor",
    
    # Healthcare
    "Healthcare Operations": "ACHE Certification, HIMSS Learning Center",
    "Patient Care Workflows": "Joint Commission Resources, Healthcare IT News",
    "Healthcare Compliance": "HIPAA Compliance Courses, CMS Regulations",
    "Process Improvement": "Lean Six Sigma Certification, AHRQ Patient Safety Institute",
    
    # Education
    "Curriculum Design": "Wiggins & McTighe Understanding by Design, Coursera Curriculum Design",
    "Learning Objectives": "Bloom's Taxonomy Resources, ABCD Objectives Framework",
    "E-learning Design": "Articulate Storyline Tutorials, ADDIE Model Resources",
    "Assessment Design": "Coursera Educational Assessment, Backward Design Principles",
    
    # Security
    "Security Fundamentals": "CompTIA Security+ Study Guide, Cybrary Ethical Hacking",
    "Threat Modeling": "Microsoft STRIDE Model, OWASP Threat Modeling",
    "Network Security": "Cisco Networking Academy, Professor Messer Security+",
    "Penetration Testing": "Hack The Box, TryHackMe, eLearnSecurity CEH",
}


TEMPLATE_LIBRARY = {
    "Machine Learning Engineer": [
        {
            "phase_name": "Python Fundamentals",
            "description": "Build a strong Python foundation for data workflows and scripting.",
            "tasks": [
                "Variables & Data Types",
                "Control Flow & Functions",
                "Object-Oriented Programming",
                "Working with Libraries"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Mathematics",
            "description": "Master the mathematical tools behind machine learning algorithms.",
            "tasks": [
                "Statistics Basics",
                "Probability Concepts",
                "Linear Algebra",
                "Calculus for Machine Learning"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Machine Learning",
            "description": "Learn core machine learning models, evaluation, and pipelines.",
            "tasks": [
                "Regression Techniques",
                "Classification Models",
                "Model Evaluation",
                "Feature Engineering"
            ],
            "base_duration": 5
        },
        {
            "phase_name": "Projects",
            "description": "Build practical projects that demonstrate real-world machine learning skills.",
            "tasks": [
                "Data Cleaning Project",
                "Model Deployment Project",
                "End-to-End Pipeline",
                "Portfolio Presentation"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Interview Preparation",
            "description": "Prepare for interviews with case studies, system design, and storytelling.",
            "tasks": [
                "Practice Technical Questions",
                "Study ML System Design",
                "Create Case Studies",
                "Mock Interviews"
            ],
            "base_duration": 3
        }
    ],
    "Software Engineer": [
        {
            "phase_name": "Programming Fundamentals",
            "description": "Strengthen your coding fundamentals across languages and tools.",
            "tasks": [
                "Data Structures Basics",
                "Control Flow & Functions",
                "Object-Oriented Programming",
                "APIs and Modules"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Algorithms & Data Structures",
            "description": "Focus on algorithmic thinking, complexity, and problem solving.",
            "tasks": [
                "Arrays & Strings",
                "Searching & Sorting",
                "Linked Lists & Trees",
                "Dynamic Programming"
            ],
            "base_duration": 6
        },
        {
            "phase_name": "Core Computer Science",
            "description": "Deepen your understanding of systems, networking, and databases.",
            "tasks": [
                "Operating Systems Basics",
                "Databases & SQL",
                "Networking Fundamentals",
                "Version Control Workflows"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Projects",
            "description": "Build software projects that demonstrate system design and collaboration.",
            "tasks": [
                "Web App Project",
                "API Development",
                "Automated Testing",
                "Deployment Workflow"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Interview Preparation",
            "description": "Practice coding interviews and polish your technical storytelling.",
            "tasks": [
                "Mock Coding Interviews",
                "System Design Preparation",
                "Resume Refinement",
                "Behavioral Questions"
            ],
            "base_duration": 3
        }
    ],
    "Data Scientist": [
        {
            "phase_name": "Python & SQL",
            "description": "Master practical data skills with Python and database querying.",
            "tasks": [
                "Pandas & NumPy",
                "SQL Querying",
                "Data Visualization",
                "Data Wrangling"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Statistics & Experimentation",
            "description": "Learn the statistics behind reliable data products.",
            "tasks": [
                "Descriptive Statistics",
                "Hypothesis Testing",
                "A/B Testing",
                "Probability Distributions"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Machine Learning",
            "description": "Apply machine learning models and evaluate results.",
            "tasks": [
                "Supervised Learning",
                "Unsupervised Learning",
                "Model Validation",
                "Feature Selection"
            ],
            "base_duration": 5
        },
        {
            "phase_name": "Projects",
            "description": "Deliver portfolio-worthy data science projects.",
            "tasks": [
                "Exploratory Analysis Project",
                "Predictive Modeling Project",
                "Dashboards & Reporting",
                "Business Storytelling"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Interview Preparation",
            "description": "Study data science interview topics and storytelling.",
            "tasks": [
                "Case Study Practice",
                "SQL Interview Questions",
                "Statistics Review",
                "Mock Interviews"
            ],
            "base_duration": 3
        }
    ],
    "Web Development": [
        {
            "phase_name": "Front-End Fundamentals",
            "description": "Learn the building blocks of modern web interfaces.",
            "tasks": [
                "HTML & CSS",
                "JavaScript Essentials",
                "Responsive Design",
                "Interactive UI Components"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Front-End Frameworks",
            "description": "Build reusable interfaces with a modern framework.",
            "tasks": [
                "React or Vue Basics",
                "State Management",
                "Component Architecture",
                "Front-End Tooling"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Back-End Systems",
            "description": "Build server-side APIs, databases, and deployments.",
            "tasks": [
                "REST API Design",
                "Database Modeling",
                "Authentication",
                "Deployment Pipelines"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Full-Stack Projects",
            "description": "Build complete applications from client to server.",
            "tasks": [
                "Portfolio Website",
                "E-commerce App",
                "Real-Time Functionality",
                "Production Deployment"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Launch & Interviews",
            "description": "Polish your portfolio and prepare for technical interviews.",
            "tasks": [
                "Build Case Studies",
                "Deploy Projects",
                "Resume & Portfolio Review",
                "Mock Interview Practice"
            ],
            "base_duration": 3
        }
    ],
    "Mobile App Developer": [
        {
            "phase_name": "Mobile Fundamentals",
            "description": "Learn the basics of mobile platform development.",
            "tasks": [
                "Platform Basics (iOS/Android)",
                "UI Patterns for Mobile",
                "Mobile UX Principles",
                "App Architecture"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Cross-Platform Frameworks",
            "description": "Build apps with a reusable cross-platform stack.",
            "tasks": [
                "React Native or Flutter",
                "State Management",
                "Native Integrations",
                "Performance Optimization"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Backend & APIs",
            "description": "Connect apps to services and data backends.",
            "tasks": [
                "API Integration",
                "Authentication",
                "Database Sync",
                "Push Notifications"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "App Projects",
            "description": "Build polished mobile applications for publishing.",
            "tasks": [
                "Todo App",
                "Messaging App",
                "E-commerce App",
                "App Store Deployment"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Launch & Growth",
            "description": "Prepare your app for release and user adoption.",
            "tasks": [
                "App Store Optimization",
                "Beta Testing",
                "User Feedback Loop",
                "Growth Strategy"
            ],
            "base_duration": 3
        }
    ],
    "DevOps Engineer": [
        {
            "phase_name": "Infrastructure Basics",
            "description": "Understand core cloud and deployment concepts.",
            "tasks": [
                "Linux Fundamentals",
                "Cloud Architecture",
                "Networking Basics",
                "Infrastructure as Code"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "CI/CD & Automation",
            "description": "Build repeatable delivery pipelines and automation.",
            "tasks": [
                "CI/CD Pipeline Setup",
                "Containerization with Docker",
                "Configuration Management",
                "Automated Testing"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Monitoring & Reliability",
            "description": "Build observability and incident-ready systems.",
            "tasks": [
                "Monitoring Tools",
                "Logging Strategy",
                "Alerting & SLAs",
                "Resilience Patterns"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Cloud Platforms",
            "description": "Use public cloud services to deploy real systems.",
            "tasks": [
                "AWS/GCP/Azure Services",
                "Serverless Patterns",
                "Identity and Access Management",
                "Cost Optimization"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Deployment Projects",
            "description": "Ship production-ready workloads and track performance.",
            "tasks": [
                "Pipeline for a Web App",
                "Infrastructure Deployment",
                "Operations Runbook",
                "Post-Launch Review"
            ],
            "base_duration": 3
        }
    ],
    "Data Engineer": [
        {
            "phase_name": "Data Fundamentals",
            "description": "Learn the building blocks of data storage and processing.",
            "tasks": [
                "Relational Databases",
                "ETL Concepts",
                "Data Modeling",
                "SQL at Scale"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Data Pipelines",
            "description": "Build reliable workflows for moving and transforming data.",
            "tasks": [
                "Batch Processing",
                "Stream Processing",
                "Data Orchestration",
                "Error Handling"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Big Data Tools",
            "description": "Work with modern data platforms and tooling.",
            "tasks": [
                "Data Lakes",
                "Spark or Hadoop",
                "Warehouse Design",
                "Data Governance"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Engineering Projects",
            "description": "Build data products and pipelines for real teams.",
            "tasks": [
                "ETL Pipeline Build",
                "Data Warehouse Project",
                "Analytics Solution",
                "Pipeline Monitoring"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Operational Readiness",
            "description": "Prepare data systems for production reliability.",
            "tasks": [
                "Monitoring & Alerts",
                "Data Quality Checks",
                "Documentation",
                "Performance Tuning"
            ],
            "base_duration": 3
        }
    ],
    "Product Manager": [
        {
            "phase_name": "Product Foundations",
            "description": "Master the core responsibilities of product management.",
            "tasks": [
                "Customer Research",
                "Market Analysis",
                "Roadmap Planning",
                "Product Strategy"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Execution & Delivery",
            "description": "Learn how to take product ideas from concept to launch.",
            "tasks": [
                "MVP Definition",
                "Feature Prioritization",
                "Working with Engineering",
                "Release Planning"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Measurement & Optimization",
            "description": "Use metrics and feedback to improve product outcomes.",
            "tasks": [
                "Analytics & KPIs",
                "Experiment Design",
                "User Feedback Loops",
                "Iterative Launches"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Stakeholder Leadership",
            "description": "Build the communication and influence skills PMs need.",
            "tasks": [
                "Roadmap Communication",
                "Cross-Functional Alignment",
                "Leadership Storytelling",
                "Decision Frameworks"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Portfolio Development",
            "description": "Create case studies and product artifacts that highlight your work.",
            "tasks": [
                "Product Case Study",
                "User Journey Mapping",
                "Launch Review",
                "Career Preparation"
            ],
            "base_duration": 3
        }
    ],
    "Marketing Specialist": [
        {
            "phase_name": "Marketing Foundations",
            "description": "Build a strong understanding of marketing principles and channels.",
            "tasks": [
                "Brand Positioning",
                "Audience Research",
                "Marketing Strategy",
                "Value Proposition"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Content & Campaigns",
            "description": "Create compelling campaigns across digital channels.",
            "tasks": [
                "Content Planning",
                "Social Media Campaigns",
                "Email Marketing",
                "Paid Media Basics"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Analytics & Growth",
            "description": "Measure impact and optimize your marketing efforts.",
            "tasks": [
                "Marketing Analytics",
                "Conversion Tracking",
                "A/B Testing",
                "Growth Experiments"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Brand Activation",
            "description": "Execute launch-ready campaigns and build brand awareness.",
            "tasks": [
                "Campaign Launch",
                "Partnership Outreach",
                "Community Engagement",
                "Performance Review"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Professional Growth",
            "description": "Build your marketing portfolio and professional presence.",
            "tasks": [
                "Case Study Creation",
                "Portfolio Development",
                "Networking",
                "Career Planning"
            ],
            "base_duration": 3
        }
    ],
    "Content Creator": [
        {
            "phase_name": "Creative Foundations",
            "description": "Develop your style, voice, and content plan.",
            "tasks": [
                "Audience Definition",
                "Content Strategy",
                "Storytelling Techniques",
                "Brand Voice"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Production Workflow",
            "description": "Build consistent content creation and publishing habits.",
            "tasks": [
                "Content Calendar",
                "Video or Article Production",
                "Editing Workflow",
                "Content Optimization"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Audience Growth",
            "description": "Grow your reach through community and distribution.",
            "tasks": [
                "Social Distribution",
                "SEO Basics",
                "Engagement Strategy",
                "Collaboration"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Monetization",
            "description": "Build revenue streams around your creative work.",
            "tasks": [
                "Product Offers",
                "Sponsorship Strategy",
                "Membership Models",
                "Affiliate Marketing"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Creative Portfolio",
            "description": "Showcase your best work and prepare for opportunities.",
            "tasks": [
                "Portfolio Creation",
                "Content Showcase",
                "Audience Feedback",
                "Career Networking"
            ],
            "base_duration": 3
        }
    ],
    "Finance Analyst": [
        {
            "phase_name": "Financial Fundamentals",
            "description": "Build a foundation in financial analysis and reporting.",
            "tasks": [
                "Financial Statements",
                "Ratio Analysis",
                "Cash Flow Basics",
                "Budgeting"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Modeling & Forecasting",
            "description": "Create financial models and forward-looking projections.",
            "tasks": [
                "Excel Modeling",
                "Forecasting Techniques",
                "Scenario Analysis",
                "KPI Tracking"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Business Insights",
            "description": "Turn financial data into actionable business recommendations.",
            "tasks": [
                "Performance Dashboards",
                "Cost Optimization",
                "Investment Analysis",
                "Presentation Skills"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Professional Tools",
            "description": "Use the tools and processes used by modern finance teams.",
            "tasks": [
                "ERP & Reporting Systems",
                "Financial Automation",
                "Forecasting Tools",
                "Data Visualization"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Career Preparation",
            "description": "Prepare for finance roles with strong communication and case studies.",
            "tasks": [
                "Financial Case Study",
                "Presentation Practice",
                "Stakeholder Communication",
                "Resume Refinement"
            ],
            "base_duration": 3
        }
    ],
    "Human Resources Professional": [
        {
            "phase_name": "HR Foundations",
            "description": "Learn the core practices of talent management and HR operations.",
            "tasks": [
                "HR Policies",
                "Recruitment Basics",
                "Employee Relations",
                "Performance Management"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Recruiting & Onboarding",
            "description": "Build a strong candidate and employee experience.",
            "tasks": [
                "Job Descriptions",
                "Interview Process",
                "Onboarding Programs",
                "Retention Strategies"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Learning & Development",
            "description": "Develop training programs and employee growth paths.",
            "tasks": [
                "Learning Plans",
                "Coaching Programs",
                "Performance Reviews",
                "Career Development"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Culture & Compliance",
            "description": "Ensure legal compliance while building a thriving workplace.",
            "tasks": [
                "Labor Law Basics",
                "Compensation Reviews",
                "Workplace Culture",
                "Diversity & Inclusion"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "HR Impact",
            "description": "Create measurable HR programs and communicate their value.",
            "tasks": [
                "HR Metrics",
                "Program Evaluation",
                "Stakeholder Reporting",
                "Strategic Planning"
            ],
            "base_duration": 3
        }
    ],
    "Healthcare Administrator": [
        {
            "phase_name": "Healthcare Systems",
            "description": "Understand the structure and operations of healthcare organizations.",
            "tasks": [
                "Healthcare Operations",
                "Regulatory Basics",
                "Patient Care Workflows",
                "Data Privacy"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Clinical Support Operations",
            "description": "Learn how to manage clinical and administrative coordination.",
            "tasks": [
                "Scheduling & Capacity",
                "Patient Engagement",
                "Clinical Support Systems",
                "Quality Assurance"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Financial & Compliance",
            "description": "Manage revenue, billing, and healthcare compliance requirements.",
            "tasks": [
                "Revenue Cycle Basics",
                "Healthcare Compliance",
                "Insurance Processes",
                "Financial Reporting"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Strategy & Improvement",
            "description": "Drive operational improvements and patient experience initiatives.",
            "tasks": [
                "Process Improvement",
                "Patient Experience",
                "Safety Programs",
                "Care Coordination"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Leadership Readiness",
            "description": "Prepare to lead healthcare teams and manage complex delivery models.",
            "tasks": [
                "Healthcare Leadership",
                "Stakeholder Communication",
                "Change Management",
                "Strategic Planning"
            ],
            "base_duration": 3
        }
    ],
    "Education Specialist": [
        {
            "phase_name": "Curriculum Design",
            "description": "Design effective learning experiences and instructional materials.",
            "tasks": [
                "Learning Objectives",
                "Course Mapping",
                "Lesson Planning",
                "Assessment Design"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Instructional Methods",
            "description": "Use teaching strategies to engage learners across formats.",
            "tasks": [
                "Active Learning",
                "E-learning Design",
                "Facilitation Skills",
                "Feedback Practices"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Learning Technology",
            "description": "Integrate tools that support modern training and education.",
            "tasks": [
                "LMS Fundamentals",
                "Digital Resources",
                "Interactive Content",
                "Analytics for Learning"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Evaluation & Improvement",
            "description": "Measure learning outcomes and refine your programs.",
            "tasks": [
                "Assessment Review",
                "Learner Feedback",
                "Course Revision",
                "Instructional Improvement"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Professional Portfolio",
            "description": "Build a strong education portfolio and career story.",
            "tasks": [
                "Teaching Portfolio",
                "Case Studies",
                "Instructional Showcase",
                "Career Planning"
            ],
            "base_duration": 3
        }
    ],
    "Cybersecurity Specialist": [
        {
            "phase_name": "Security Fundamentals",
            "description": "Learn core security principles and risk management.",
            "tasks": [
                "Threat Modeling",
                "Network Security",
                "Identity Management",
                "Security Policies"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "SecOps & Monitoring",
            "description": "Build and monitor secure operations in real environments.",
            "tasks": [
                "Security Monitoring",
                "Incident Response",
                "Log Analysis",
                "Vulnerability Management"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Application Security",
            "description": "Protect applications with secure development and testing.",
            "tasks": [
                "Secure Coding Practices",
                "Penetration Testing",
                "Code Reviews",
                "Security Automation"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Compliance & Governance",
            "description": "Understand frameworks and controls for secure systems.",
            "tasks": [
                "Compliance Standards",
                "Risk Assessments",
                "Audit Preparation",
                "Policy Implementation"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Security Projects",
            "description": "Deliver a secure system or hardening project end to end.",
            "tasks": [
                "Security Architecture Review",
                "Security Tooling Integration",
                "Incident Response Plan",
                "Security Assessment Report"
            ],
            "base_duration": 3
        }
    ],
    "UI/UX Designer": [
        {
            "phase_name": "Design Fundamentals",
            "description": "Master the principles of visual design and interaction.",
            "tasks": [
                "Color Theory",
                "Typography Basics",
                "Layout & Composition",
                "Design Systems"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "UX Research",
            "description": "Understand user behavior, interviews, and journey mapping.",
            "tasks": [
                "User Interviews",
                "Personas & Journeys",
                "Wireframing",
                "Usability Testing"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Interface Design",
            "description": "Create polished interfaces for digital products.",
            "tasks": [
                "High-Fidelity Mockups",
                "Prototype Interactions",
                "Design Tools Workflow",
                "Accessibility Review"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Portfolio Projects",
            "description": "Build a compelling design portfolio that tells a story.",
            "tasks": [
                "Case Study Creation",
                "Design System Showcase",
                "Prototype Sharing",
                "Client Presentation"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Interview Preparation",
            "description": "Prepare for design critiques, portfolio reviews, and interviews.",
            "tasks": [
                "Portfolio Review",
                "Design Critique Practice",
                "Storytelling Session",
                "Mock Interviews"
            ],
            "base_duration": 3
        }
    ],
    "Product-Based Interview Prep": [
        {
            "phase_name": "Foundational Study",
            "description": "Review the core subjects required for product-based roles.",
            "tasks": [
                "Data Structures & Algorithms",
                "System Design Basics",
                "Problem Solving Practice",
                "Behavioral Question Review"
            ],
            "base_duration": 5
        },
        {
            "phase_name": "Deep Practice",
            "description": "Build the muscle memory needed for high-quality interview performance.",
            "tasks": [
                "Daily Coding Challenges",
                "Mock Interview Sessions",
                "System Design Case Studies",
                "Architecture Review"
            ],
            "base_duration": 5
        },
        {
            "phase_name": "Product Sense",
            "description": "Develop product thinking and GTM awareness for company-fit conversations.",
            "tasks": [
                "Product Case Studies",
                "Customer Journey Mapping",
                "Feature Prioritization Exercises",
                "Go-to-Market Strategy Review"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Project & Portfolio",
            "description": "Build a small set of projects that illustrate product and technical skills.",
            "tasks": [
                "Build a Product Case",
                "Write System Design Docs",
                "Create a Product Demo",
                "Publish Case Studies"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Interview Readiness",
            "description": "Prepare for live interviews and company-specific expectations.",
            "tasks": [
                "Practice Mock Interviews",
                "Study Company Frameworks",
                "Refine Your Pitch",
                "Final Review Sessions"
            ],
            "base_duration": 3
        }
    ],
    "Entrepreneur": [
        {
            "phase_name": "Business Fundamentals",
            "description": "Define your vision, market, and business model.",
            "tasks": [
                "Value Proposition",
                "Market Research",
                "Customer Segments",
                "Business Model Canvas"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Product Strategy",
            "description": "Build a product plan that solves real customer needs.",
            "tasks": [
                "MVP Definition",
                "Competitor Analysis",
                "Pricing Strategy",
                "Roadmap Planning"
            ],
            "base_duration": 3
        },
        {
            "phase_name": "Go-To-Market",
            "description": "Prepare channels, messaging, and launch readiness.",
            "tasks": [
                "Brand Positioning",
                "Go-To-Market Plan",
                "Sales Funnel",
                "Marketing Campaign"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Operations & Funding",
            "description": "Set up operations, legal structure, and runway planning.",
            "tasks": [
                "Legal Checklist",
                "Cash Flow Planning",
                "Team Structure",
                "Fundraising Strategy"
            ],
            "base_duration": 4
        },
        {
            "phase_name": "Launch & Growth",
            "description": "Launch your business and measure early traction.",
            "tasks": [
                "Launch Plan",
                "Customer Feedback Loop",
                "Growth Experiments",
                "Partnership Outreach"
            ],
            "base_duration": 4
        }
    ]
}

USER_LEVEL_MULTIPLIER = {
    "Beginner": 1.35,
    "Intermediate": 1.0,
    "Advanced": 0.8
}


def _normalize_goal_category(goal_category: str) -> str:
    return goal_category.strip()


def _phase_duration(base_duration: int, current_level: str, weekly_hours: int) -> int:
    level_weight = USER_LEVEL_MULTIPLIER.get(current_level, 1.0)
    hours_factor = max(0.5, min(1.5, 12 / max(weekly_hours, 1)))
    return max(1, int(round(base_duration * level_weight * hours_factor)))


def calculate_phase_progress(tasks: List[RoadmapTask]) -> int:
    if not tasks:
        return 0
    completed = sum(1 for task in tasks if task.completed)
    return int(round((completed / len(tasks)) * 100))


def calculate_roadmap_progress(phases: List[RoadmapPhase]) -> int:
    if not phases:
        return 0
    weighted_sum = sum(phase.progress * max(phase.duration_weeks, 1) for phase in phases)
    total_weight = sum(max(phase.duration_weeks, 1) for phase in phases)
    return int(round(weighted_sum / total_weight)) if total_weight else 0


def _build_phase_deadline(start_date: date, weeks: int) -> str:
    return (start_date + timedelta(weeks=weeks)).isoformat()


def generate_roadmap(
    goal: str,
    goal_category: str,
    user_type: str,
    current_level: str,
    target_date: date,
    weekly_hours: int,
    notes: str,
    resources: str,
) -> Roadmap:
    category = _normalize_goal_category(goal_category)
    template = TEMPLATE_LIBRARY.get(category) or TEMPLATE_LIBRARY["Software Engineer"]
    phase_objects: List[RoadmapPhase] = []
    today = date.today()
    phase_start = today

    for entry in template:
        duration = _phase_duration(entry["base_duration"], current_level, weekly_hours)
        tasks = []
        for task_name in entry["tasks"]:
            tasks.append(RoadmapTask(id=None, phase_id=None, task_name=task_name, completed=0, deadline=_build_phase_deadline(phase_start, duration)))

        # Get phase-specific resources from mapping
        phase_resources = PHASE_RESOURCES.get(entry["phase_name"], "")
        
        phase_objects.append(
            RoadmapPhase(
                id=None,
                roadmap_id=None,
                phase_name=entry["phase_name"],
                description=entry["description"],
                duration_weeks=duration,
                progress=0,
                status="Not Started",
                tasks=tasks,
                resources=phase_resources,
            )
        )
        phase_start += timedelta(weeks=duration)

    estimated_completion = _build_phase_deadline(today, sum(phase.duration_weeks for phase in phase_objects))
    goal_summary = (
        f"Create a step-by-step roadmap for {user_type} aiming to become a {goal}. "
        f"This plan balances skill growth, milestone work, and interview readiness."
    )

    roadmap = Roadmap(
        id=None,
        goal=goal,
        goal_category=category,
        user_type=user_type,
        current_level=current_level,
        target_date=target_date.isoformat(),
        weekly_hours=weekly_hours,
        notes=notes,
        resources=resources,
        progress=0,
        created_at=datetime.now().isoformat(),
        phases=phase_objects,
    )
    setattr(roadmap, "goal_summary", goal_summary)
    setattr(roadmap, "estimated_completion", estimated_completion)
    return roadmap
