#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

// Structure for adjacency list node
struct Node {
    int dest;
    struct Node* next;
};

// Structure for adjacency list
struct List {
    struct Node* head;
};

// Structure for graph
struct Graph {
    int V;
    struct List* array;
};

// Structure for stack
struct Stack {
    int top;
    unsigned capacity;
    int* array;
};

// Stack operations
struct Stack* createStack(unsigned capacity) {
    struct Stack* stack = (struct Stack*)malloc(sizeof(struct Stack));
    stack->capacity = capacity;
    stack->top = -1;
    stack->array = (int*)malloc(stack->capacity * sizeof(int));
    return stack;
}

bool isStackFull(struct Stack* stack) {
    return stack->top == stack->capacity - 1;
}

bool isStackEmpty(struct Stack* stack) {
    return stack->top == -1;
}

void push(struct Stack* stack, int item) {
    if (isStackFull(stack)) {
        return;
    }
    stack->array[++stack->top] = item;
}

int pop(struct Stack* stack) {
    if (isStackEmpty(stack)) {
        return -1;
    }
    return stack->array[stack->top--];
}

// Graph operations
struct Node* createNode(int dest) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->dest = dest;
    newNode->next = NULL;
    return newNode;
}

struct Graph* createGraph(int V) {
    struct Graph* graph = (struct Graph*)malloc(sizeof(struct Graph));
    graph->V = V;
    
    // Create array of adjacency lists
    graph->array = (struct List*)malloc(V * sizeof(struct List));
    
    // Initialize each adjacency list as empty
    for (int i = 0; i < V; i++) {
        graph->array[i].head = NULL;
    }
    
    return graph;
}

void addEdge(struct Graph* graph, int src, int dest) {
    // Add edge from src to dest
    struct Node* newNode = createNode(dest);
    newNode->next = graph->array[src].head;
    graph->array[src].head = newNode;
}

// Function to fill stack with vertices in order of finishing times
void fillOrder(struct Graph* graph, int v, bool visited[], struct Stack* stack) {
    // Mark current node as visited
    visited[v] = true;
    
    // Recur for all vertices adjacent to this vertex
    struct Node* node = graph->array[v].head;
    while (node != NULL) {
        if (!visited[node->dest]) {
            fillOrder(graph, node->dest, visited, stack);
        }
        node = node->next;
    }
    
    // All vertices reachable from v are processed, push v to stack
    push(stack, v);
}

// Function to get transpose of a graph (reverse all edges)
struct Graph* getTranspose(struct Graph* graph) {
    struct Graph* g = createGraph(graph->V);
    
    for (int v = 0; v < graph->V; v++) {
        struct Node* node = graph->array[v].head;
        while (node != NULL) {
            addEdge(g, node->dest, v);
            node = node->next;
        }
    }
    
    return g;
}

// DFS traversal of the graph
void DFSUtil(struct Graph* graph, int v, bool visited[], int component[], int compId) {
    // Mark current node as visited and add to component
    visited[v] = true;
    component[v] = compId;
    
    // Recur for all vertices adjacent to this vertex
    struct Node* node = graph->array[v].head;
    while (node != NULL) {
        if (!visited[node->dest]) {
            DFSUtil(graph, node->dest, visited, component, compId);
        }
        node = node->next;
    }
}

// The main function that finds strongly connected components
int* kosarajuSCC(struct Graph* graph, int* numComponents) {
    int V = graph->V;
    // Step 1: Create a stack and fill it with vertices in order of finishing times
    struct Stack* stack = createStack(V);
    // Mark all vertices as not visited (for first DFS)
    bool* visited = (bool*)malloc(V * sizeof(bool));
    for (int i = 0; i < V; i++) {
        visited[i] = false;
    }
    // Fill vertices in stack according to their finishing times
    for (int i = 0; i < V; i++) {
        if (!visited[i]) {
            fillOrder(graph, i, visited, stack);
        }
    }
    // Step 2: Create a reversed graph
    struct Graph* gr = getTranspose(graph);
    // Step 3: Mark all vertices as not visited (for second DFS)
    for (int i = 0; i < V; i++) {
        visited[i] = false;
    }
    // Array to store component ID for each vertex
    int* component = (int*)malloc(V * sizeof(int));
    for (int i = 0; i < V; i++) {
        component[i] = -1;
    }
    int compId = 0;
    // Process all vertices in order defined by stack
    while (!isStackEmpty(stack)) {
        int v = pop(stack);
        if (!visited[v]) {
            DFSUtil(gr, v, visited, component, compId);
            compId++;
        }
    }
    *numComponents = compId;
    // Clean up
    free(visited);
    free(stack->array);
    free(stack);
    // We need to free the transpose graph properly
    // This is simplified - in production code, you'd want a proper graph deallocation function
    for (int i = 0; i < gr->V; i++) {
        struct Node* node = gr->array[i].head;
        while (node != NULL) {
            struct Node* temp = node;
            node = node->next;
            free(temp);
        }
    }
    free(gr->array);
    free(gr);
    return component;
}

// Function to print the components
void printComponents(int* component, int V, int numComponents) {
    printf("Number of strongly connected components: %d\n\n", numComponents);
    // Create an array to store vertices for each component
    int** components = (int**)malloc(numComponents * sizeof(int*));
    int* compSizes = (int*)calloc(numComponents, sizeof(int));
    // First pass: count vertices in each component
    for (int i = 0; i < V; i++) {
        compSizes[component[i]]++;
    }
    // Allocate memory for each component
    for (int i = 0; i < numComponents; i++) {
        components[i] = (int*)malloc(compSizes[i] * sizeof(int));
        compSizes[i] = 0; // Reset to use as index
    }
    // Second pass: fill vertices into components
    for (int i = 0; i < V; i++) {
        int compId = component[i];
        components[compId][compSizes[compId]++] = i;
    }
    // Print components
    for (int i = 0; i < numComponents; i++) {
        printf("Component %d: ", i + 1);
        for (int j = 0; j < compSizes[i]; j++) {
            printf("%d", components[i][j]);
            if (j < compSizes[i] - 1) {
                printf(", ");
            }
        }
        printf("\n");
        free(components[i]);
    }
    free(components);
    free(compSizes);
}

// Test the algorithm
int main() {
    printf("Kosaraju's Algorithm for Strongly Connected Components\n");
    printf("=====================================================\n\n");
    // Create a sample graph
    int V = 8;
    struct Graph* graph = createGraph(V);
    // Add edges (directed graph)
    addEdge(graph, 0, 1);
    addEdge(graph, 1, 2);
    addEdge(graph, 2, 0);
    addEdge(graph, 2, 3);
    addEdge(graph, 3, 4);
    addEdge(graph, 4, 5);
    addEdge(graph, 5, 3);
    addEdge(graph, 6, 5);
    addEdge(graph, 6, 7);
    addEdge(graph, 7, 6);
    printf("Graph created with %d vertices\n", V);
    printf("Edges:\n");
    printf("0 -> 1\n");
    printf("1 -> 2\n");
    printf("2 -> 0, 3\n");
    printf("3 -> 4\n");
    printf("4 -> 5\n");
    printf("5 -> 3\n");
    printf("6 -> 5, 7\n");
    printf("7 -> 6\n\n");
    // Find strongly connected components
    int numComponents;
    int* component = kosarajuSCC(graph, &numComponents);
    // Print results
    printComponents(component, V, numComponents);
    // Clean up
    free(component);
    // Free the original graph
    for (int i = 0; i < V; i++) {
        struct Node* node = graph->array[i].head;
        while (node != NULL) {
            struct Node* temp = node;
            node = node->next;
            free(temp);
        }
    }
    free(graph->array);
    free(graph);
    printf("\n=====================================================\n");
    return 0;
}
