#ifndef HASHMAP_H
#define HASHMAP_H

#include <string>
#include <vector>

using namespace std;

struct student {
    string id;
    string name;
    string className;
    string major;
    string year;
    string email;
    string status;
    float gpa;
};

struct node {
    student data;
    node* prev;
    node* next;
};

struct hashnode {
    string key;
    node* targetnode;
    hashnode* next;
    hashnode(string k, node* target);
};

class Hashmap {
private:
    int capacity;
    vector<hashnode*> table;
    int hashFunction(string key);
    
public:
    Hashmap();
    void putsv(string key, node* targetnode);
    node* getsv(string key);
    void removesv(string key);
    ~Hashmap();
};

#endif