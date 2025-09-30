# CrewAI Trip Planning Multi-Agent System Architecture

## System Overview Diagram

```mermaid
graph TB
    %% User Input
    User[👤 User Input<br/>Trip Details] --> Crew[🎯 CrewAI Crew Manager<br/>🧠 Manager LLM]
    
    %% Crew Configuration
    Crew --> |Orchestrates| Phase1[📊 Phase 1: Parallel Research]
    
    %% Phase 1: Research Agents (Parallel)
    Phase1 --> Agent1[🏛️ Attractions Researcher<br/>🧠 Agent LLM<br/>🔧 Function-calling LLM]
    Phase1 --> Agent2[🍽️ Restaurant Researcher<br/>🧠 Agent LLM<br/>🔧 Function-calling LLM]
    Phase1 --> Agent3[🚗 Transportation Researcher<br/>🧠 Agent LLM<br/>🔧 Function-calling LLM]
    
    %% Tools
    Agent1 --> |Uses| Tools1[🔍 SerperDevTool<br/>🌐 ScrapeWebsiteTool]
    Agent2 --> |Uses| Tools2[🔍 SerperDevTool<br/>🌐 ScrapeWebsiteTool]
    Agent3 --> |Uses| Tools3[🔍 SerperDevTool<br/>🌐 ScrapeWebsiteTool]
    
    %% Research Outputs
    Agent1 --> Output1[📋 Attractions Report<br/>15-20 attractions, ratings, hours]
    Agent2 --> Output2[📋 Restaurant Report<br/>20-25 dining options, prices]
    Agent3 --> Output3[📋 Transportation Report<br/>Flights, local transport, costs]
    
    %% Phase 2: Synthesis
    Output1 --> Phase2[🎨 Phase 2: Synthesis]
    Output2 --> Phase2
    Output3 --> Phase2
    
    Phase2 --> Agent4[🎨 DaVinci Synthesizer<br/>🧠 Agent LLM<br/>❌ No Tools<br/>📚 Context from all research]
    
    Agent4 --> Output4[📋 Comprehensive Itinerary<br/>Day-by-day schedule, integrated plan]
    
    %% Phase 3: Optimization
    Output4 --> Phase3[🧠 Phase 3: Optimization]
    Phase3 --> Agent5[🧠 Einstein Optimizer<br/>🧠 Agent LLM<br/>❌ No Tools<br/>📚 Context from synthesis]
    
    Agent5 --> FinalOutput[✨ Final Optimized Itinerary<br/>🎯 OptimizedItinerary Model]
    
    %% Memory and Configuration
    Memory[🧠 Crew Memory<br/>Context Retention] -.-> Crew
    Cache[💾 Crew Cache<br/>Efficiency] -.-> Crew
    RateLimit[⚡ Rate Limiting<br/>max_rpm=30] -.-> Crew
    Verbose[📢 Verbose Logging<br/>Detailed Output] -.-> Crew
    
    %% Styling
    classDef userClass fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef crewClass fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef agentClass fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef toolClass fill:#fff3e0,stroke:#e65100,stroke-width:2px
    classDef outputClass fill:#fce4ec,stroke:#880e4f,stroke-width:2px
    classDef configClass fill:#f1f8e9,stroke:#33691e,stroke-width:1px,stroke-dasharray: 5 5
    
    class User userClass
    class Crew crewClass
    class Agent1,Agent2,Agent3,Agent4,Agent5 agentClass
    class Tools1,Tools2,Tools3 toolClass
    class Output1,Output2,Output3,Output4,FinalOutput outputClass
    class Memory,Cache,RateLimit,Verbose configClass
```

## LLM Usage Detailed Flow

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant M as 🧠 Manager LLM
    participant A1 as 🏛️ Attractions Agent
    participant F1 as 🔧 Function-calling LLM
    participant T1 as 🔍 Tools
    participant A2 as 🍽️ Restaurant Agent
    participant A3 as 🚗 Transport Agent
    participant D as 🎨 DaVinci Agent
    participant E as 🧠 Einstein Agent
    participant Mem as 💾 Memory
    
    %% Phase 1: Research
    U->>M: Trip Details Input
    M->>Mem: Store user requirements
    
    Note over M: Manager LLM coordinates parallel research
    par Parallel Research
        M->>A1: Research attractions task
        A1->>F1: Need to search attractions
        F1->>T1: Extract search parameters
        T1-->>A1: Search results
        A1->>A1: 🧠 Agent LLM processes & analyzes data
        A1->>Mem: Store attractions research
    and
        M->>A2: Research restaurants task  
        A2->>F1: Need to search restaurants
        F1->>T1: Extract search parameters
        T1-->>A2: Search results
        A2->>A2: 🧠 Agent LLM processes & analyzes data
        A2->>Mem: Store restaurant research
    and
        M->>A3: Research transportation task
        A3->>F1: Need to search transport
        F1->>T1: Extract search parameters  
        T1-->>A3: Search results
        A3->>A3: 🧠 Agent LLM processes & analyzes data
        A3->>Mem: Store transport research
    end
    
    %% Phase 2: Synthesis
    Note over M: Manager LLM coordinates synthesis
    M->>D: Compile itinerary task
    D->>Mem: Retrieve all research data
    D->>D: 🧠 Agent LLM synthesizes & creates itinerary
    D->>Mem: Store draft itinerary
    
    %% Phase 3: Optimization
    Note over M: Manager LLM coordinates optimization
    M->>E: Optimize itinerary task
    E->>Mem: Retrieve draft itinerary
    E->>E: 🧠 Agent LLM optimizes & finalizes
    E->>U: ✨ Final Optimized Itinerary
```

## LLM Roles and Responsibilities

```mermaid
mindmap
  root((🧠 LLM Usage<br/>in System))
    🎯 Manager LLM
      Workflow Coordination
      Task Delegation
      Agent Communication
      Process Management
      Sequential Control
    🔧 Function-calling LLM
      Tool Parameter Extraction
      API Call Formatting
      Search Query Optimization
      Web Scraping Instructions
      Structured Data Handling
    🤖 Agent LLMs
      Research Analysis
        Data Processing
        Information Synthesis
        Report Generation
        Quality Assessment
      Creative Synthesis
        Itinerary Creation
        Flow Optimization
        Balance Maintenance
        User Preference Integration
      Scientific Optimization
        Route Planning
        Cost Analysis
        Time Management
        Efficiency Maximization
    💾 Memory System
      Context Retention
      Cross-task Information
      User Preference Storage
      Research Data Persistence
```

## System Configuration Details

```mermaid
graph LR
    subgraph "🔧 System Configuration"
        A[memory=True<br/>🧠 Context Retention] 
        B[cache=True<br/>💾 Performance Optimization]
        C[verbose=True<br/>📢 Detailed Logging]
        D[max_rpm=30<br/>⚡ Rate Limiting]
        E[allow_delegation=False<br/>🚫 Specialization Enforcement]
    end
    
    subgraph "🎯 Benefits"
        A --> A1[Coherent multi-task context]
        B --> B1[Faster repeated operations]
        C --> C1[Debugging & monitoring]
        D --> D1[API stability & cost control]
        E --> E1[Quality & accountability]
    end
    
    subgraph "🧠 LLM Integration Points"
        F[Gemini LLM<br/>gemini/gemini-2.0-flash]
        F --> G[All Agent Brains]
        F --> H[Manager Coordination]
        F --> I[Function Calling]
    end
```

## Key Insights

### 🎯 **LLM Usage Strategy**
- **Single LLM Model**: All components use the same Gemini model for consistency
- **Multiple Roles**: Same LLM serves different purposes (agent brain, manager, function-calling)
- **Specialized Contexts**: Each agent gets domain-specific instructions and context

### ⚡ **Performance Optimizations**
- **Parallel Research**: 3 agents work simultaneously in Phase 1
- **Sequential Synthesis**: Logical flow from research → synthesis → optimization  
- **Memory Persistence**: Context maintained across all phases
- **Rate Limiting**: Controlled API usage for stability

### 🎨 **Design Philosophy**
- **Specialization**: Each agent has one clear expertise area
- **No Tool Overlap**: Research agents use tools, synthesis/optimization agents use context
- **Clear Handoffs**: Manager LLM coordinates smooth transitions between phases
- **Quality Focus**: No delegation ensures expert-level outputs
