#ifndef SMANAGER_H
#define SMANAGER_H

#include "Hashmap.h"
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>

class Smanager {
private:
    node* head;
    node* tail;
    Hashmap indexmap; 

    // Các hàm phụ trợ được đưa vào private
    node* split(node* head);
    node* merge(node* first, node* second);
    node* mergesort(node* head);
    node* creatnode(student s);

public:
    Smanager();
    void sort_by_gpa();
    void Addstudent(string id, string name, string className, string major, string year, string email, string status, float gpa);
    bool Deletestudent(string targetid);
    bool UpdateStudent(string targetid, string new_name, string new_class, string new_major, string new_year, string new_email, string new_status, float new_gpa);
    bool searchstudent(string targetid);
    void searchstudentbygpa(float targetgpa);
    void ExportToPython();
    void LoadFromFile(string filename);
    void Savefile(string filename);
    ~Smanager();
};

#endif