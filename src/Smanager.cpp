#include "Smanager.h"

Smanager::Smanager() {
    head = NULL;
    tail = NULL;
}

node* Smanager::split(node* head) {
    node* fast = head;
    node* slow = head;
    while (fast->next != NULL && fast->next->next != NULL) {
        fast = fast->next->next;
        slow = slow->next;
    }
    node* temp = slow->next;
    slow->next = NULL;
    if (temp != NULL) temp->prev = NULL;
    return temp;
}

node* Smanager::merge(node* first, node* second) {
    if (first == NULL) return second;
    if (second == NULL) return first;
    if (first->data.gpa >= second->data.gpa) { 
        first->next = merge(first->next, second);
        first->next->prev = first;
        first->prev = NULL;
        return first;
    } else {
        second->next = merge(first, second->next);
        second->next->prev = second;
        second->prev = NULL;
        return second;
    }
}

node* Smanager::mergesort(node* head) {
    if (head == NULL || head->next == NULL) return head;
    node* second_half = split(head);
    head = mergesort(head);
    second_half = mergesort(second_half);
    return merge(head, second_half);
}

void Smanager::sort_by_gpa() {
    if (head == NULL) return;
    if (head->next == NULL) return;
    head = mergesort(head);
    node* current = head;
    while (current->next != NULL) {
        current = current->next;
    }
    tail = current;
}

node* Smanager::creatnode(student s) {
    node* Newnode = new node();
    Newnode->data = s;
    Newnode->next = NULL;
    Newnode->prev = NULL;
    return Newnode;
}

void Smanager::Addstudent(string id, string name, string className, string major, string year, string email, string status, float gpa) {
    student s = {id, name, className, major, year, email, status, gpa};
    node* Newnode = creatnode(s);
    
    if (indexmap.getsv(id) != NULL) {
        delete Newnode; 
        return; 
    }
    
    if (head == NULL) {
        head = tail = Newnode;
    } else {
        tail->next = Newnode;
        Newnode->prev = tail;
        tail = Newnode;
    }
    indexmap.putsv(id, Newnode); 
}

bool Smanager::Deletestudent(string targetid) {
    node* current = indexmap.getsv(targetid);
    if (current == NULL) return false;

    if (current == head && current == tail) {
        head = tail = NULL;
    } else if (current == head) {
        head = head->next;
        if (head != NULL) head->prev = NULL; 
    } else if (current == tail) {
        tail = tail->prev;
        if (tail != NULL) tail->next = NULL; 
    } else {
        current->prev->next = current->next;
        current->next->prev = current->prev;
    }
    
    delete current;
    indexmap.removesv(targetid); 
    return true;
}

bool Smanager::UpdateStudent(string targetid, string new_name, string new_class, string new_major, string new_year, string new_email, string new_status, float new_gpa) {
    node* current = indexmap.getsv(targetid);
    if (current == NULL) return false; 

    current->data.name = new_name;
    current->data.className = new_class;
    current->data.major = new_major;
    current->data.year = new_year;
    current->data.email = new_email;
    current->data.status = new_status;
    current->data.gpa = new_gpa;
    return true;
}

bool Smanager::searchstudent(string targetid) {
    node* current = indexmap.getsv(targetid);
    if (current == NULL) return false;
    cout << current->data.id << "," << current->data.name << "," 
         << current->data.className << "," << current->data.major << "," 
         << current->data.year << "," << current->data.email << "," 
         << current->data.status << "," << current->data.gpa << "\n";
    return true;
}

void Smanager::searchstudentbygpa(float targetgpa) {
    node* current = head;
    bool found = false;
    while (current != NULL) {
        if (current->data.gpa == targetgpa) {
            cout << current->data.id << "," << current->data.name << "," 
                 << current->data.className << "," << current->data.major << "," 
                 << current->data.year << ","  << current->data.email << "," 
                 << current->data.status << "," << current->data.gpa << "\n";
            found = true;
        }
        current = current->next;
    }
    if (!found) {
        cout << "ERROR_NOT_FOUND\n";
    }
}

void Smanager::ExportToPython() {
    node* curr = head;
    while (curr != NULL) {
        cout << curr->data.id << "," << curr->data.name << "," 
             << curr->data.className << "," << curr->data.major << "," 
             << curr->data.year << ","  << curr->data.email << "," 
             << curr->data.status << "," << curr->data.gpa << "\n";
        curr = curr->next;
    }
}

void Smanager::LoadFromFile(string filename) {
    ifstream file(filename);
    if (!file.is_open()) return;

    string line;
    while (getline(file, line)) {
        if (line.empty()) continue;
        stringstream ss(line);
        string id, name, className, major, year, email, status, gpa_str;

        getline(ss, id, ','); getline(ss, name, ','); getline(ss, className, ','); getline(ss, major, ',');
        getline(ss, year, ','); getline(ss, email, ','); getline(ss, status, ',');
        getline(ss, gpa_str, ',');

        if (!id.empty() && !name.empty() && !gpa_str.empty()) {
            Addstudent(id, name, className, major, year, email, status, stof(gpa_str));
        }
    }
    file.close();
}

void Smanager::Savefile(string filename) {
    ofstream file(filename);
    if (!file.is_open()) return;
    
    node* current = head;
    while (current != NULL) {
        file << current->data.id << "," << current->data.name << "," 
             << current->data.className << "," << current->data.major << "," 
             << current->data.year << ","  << current->data.email << "," 
             << current->data.status << "," << current->data.gpa << "\n";
        current = current->next;
    }
    file.close(); 
}

Smanager::~Smanager() {
    node* current = head;
    while (current != NULL) {
        node* next_node = current->next;
        delete current;
        current = next_node;
    }
}