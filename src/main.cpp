#include "Smanager.h"
#include <iostream>
#include <string>

using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    Smanager sm;
    string db_file = "data/data.txt";
    ifstream testfile(db_file);
    if (!testfile.is_open()) {
        testfile.close();
        db_file = "../data/data.txt";
        testfile.open(db_file);
    }
    if (!testfile.is_open()) {
        testfile.close();
        db_file = "data.txt";
    }
    sm.LoadFromFile(db_file);
    
    int choice;
    if (!(cin >> choice)) return 0;
    
    if (choice == 1) { 
        string id, name, className, major, year, email, status;
        float gpa;
        cin >> id; cin.ignore();         
        getline(cin, name); getline(cin, className); getline(cin, major); getline(cin, year);       
        getline(cin, email); getline(cin, status); 
        cin >> gpa;

        sm.Addstudent(id, name, className, major, year, email, status, gpa);
        sm.Savefile(db_file); 
        cout << "SUCCESS_ADD\n";
    }
    else if (choice == 2) { 
        string id;
        cin >> id;
        if (sm.Deletestudent(id)) {
            sm.Savefile(db_file);
            cout << "SUCCESS_DELETE\n"; 
        } else {
            cout << "ERROR_NOT_FOUND\n";
        }
    }
    else if (choice == 3) { 
        sm.ExportToPython();
    }
    else if (choice == 4) { 
        sm.sort_by_gpa();
        sm.Savefile(db_file);
        cout << "SUCCESS_SORT\n"; 
    }
    else if (choice == 5) { 
        string id, name, className, major, year, email, status;
        float gpa;
        cin >> id; cin.ignore();         
        getline(cin, name); getline(cin, className); getline(cin, major); getline(cin, year);       
        getline(cin, email); getline(cin, status); 
        cin >> gpa;

        if (sm.UpdateStudent(id, name, className, major, year, email, status, gpa)) {
            sm.Savefile(db_file);
            cout << "SUCCESS_UPDATE\n";
        } else {
            cout << "ERROR_NOT_FOUND\n";
        }
    }
    else if (choice == 6) { 
        string id;
        cin >> id;
        if (!sm.searchstudent(id)) {
            cout << "ERROR_NOT_FOUND\n";
        }
    }
    else if (choice == 7) { 
        float gpa;
        cin >> gpa;
        sm.searchstudentbygpa(gpa);
    }
    return 0;
}