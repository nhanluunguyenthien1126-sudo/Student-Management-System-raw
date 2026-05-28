#include "Hashmap.h"

hashnode::hashnode(string k, node* target) {
    key = k;
    targetnode = target;
    next = NULL;
}

Hashmap::Hashmap() {
    capacity = 100;
    table.assign(capacity, NULL);
}

int Hashmap::hashFunction(string key) {
    int hashValue = 0;
    for(char c : key){
        hashValue = (hashValue * 31 + c) % capacity;
    }
    return hashValue;
}

void Hashmap::putsv(string key, node* targetnode) {
    int index = hashFunction(key);
    hashnode* newnode = table[index];
    while(newnode != NULL){
        if(newnode->key == key){
            newnode->targetnode = targetnode;
            return;
        }
        newnode = newnode->next;
    }
    hashnode* newhashnode = new hashnode(key, targetnode);
    newhashnode->next = table[index];
    table[index] = newhashnode;
}

node* Hashmap::getsv(string key) {
    int index = hashFunction(key);
    hashnode* newnode = table[index];
    while(newnode != NULL){
        if(newnode->key == key){
            return newnode->targetnode;
        }
        newnode = newnode->next;
    }
    return NULL;
}

void Hashmap::removesv(string key) {
    int index = hashFunction(key);
    hashnode* newnode = table[index];
    hashnode* prev = NULL;
    while(newnode != NULL){
        if(newnode->key == key){
            if(prev == NULL){
                table[index] = newnode->next;
            }
            else{
                prev->next = newnode->next;
            }
            delete newnode;
            return;
        }
        prev = newnode;
        newnode = newnode->next;
    }
}

Hashmap::~Hashmap() {
    for(int i = 0; i < capacity; i++) {
        hashnode* newnode = table[i];
        while (newnode != NULL) {
            hashnode* temp = newnode;
            newnode = newnode->next;
            delete temp;
        }
    }
}