#!/usr/bin/env python
# coding: utf-8

# In[13]:


#This script parses through a FASTQ file and prints its squence output


#this script will be using two fastq files(father & child) as examples 

#A FASTQ fileis a plain txt file, that follows a strict 4-line repeating pattern for every single frag of DNA read by a machine:
#FASTQ DESCRIPTION;
#line 1: the Header starts with an (@) symbol, this contains the unique ID of the DNA frag or the sequencer machine details.
#line2: the Sequence followed immediately afer the (@) symbol (ATCG), representing the patients DNA
#line 3: the Seperator, a simple plus(+) symbol is followed after, acing as a buffer line
#line 4:the Quality Score: next follows a string of random symbols (I, H, !). each of the string symbols represent a "Phred Quality score"(eg, the string symbol "!"
# means high error probaility, while "I" means max accuracy)

#now open FASTQ txt file, ill use the "with open and "r"", coupled with ".readlines()" method when it comes to its file handling
with open("child.fastq", "r") as f:
    #will create variable with lines and use the .readlines() method to read the entire txt file, which will also turn the file 
    #into python list of text strings,   
    lines = f.readlines()

#now ill use loops to loop over each seq lines of all children. specifivally 4 lines cause FASTQ files repeats its structure every 4 lines
for i in range(0, len(lines), 4):
    #now ill give each lines a variable according to what they represent
    header = lines[i].strip()
    sequence = lines[i+1].strip()
    plus = lines[i+2].strip()
    quality = lines[i+3].strip()

# print to see if my loop and code works, and because we opened using "with open" statement we print using the format  (f "Read: {sequences}") 
    print(f"Read: {sequence}")



# In[14]:


#Next procedure : 
#this script adds a condidtional statements to check for error in Quality Score and prints its output making our code perform tasks


with open("father.fastq", "r") as f:
#i will create variable with lines and use the .readlines() method to read the entire txt file, which will also turn the file 
#into python list of text strings,   
    lines = f.readlines()     

print ("----- Running Genomic Quality Control -------")

#now ill use loops to loop over each seq lines of all fathers. specifivally 4 lines cause FASTQ files repeats its structure every 4 lines
for i in range(0, len(lines), 4):
    #now ill give each lines a variable according to what they represent
    header = lines[i].strip()  
    sequence = lines[i+1].strip()  
    plus = lines[i+2].strip()
    quality = lines[i+3].strip()
    #now "if " cond statement to check if the read contains bad machine quality scores and "else" for passed quality score(seuence)
    if "!" in quality:
        print(f"DROPPED BAD READ: {header}(Reason: Low Sequencing Quality)")
    else:
        print(f"PASSED QUALITY CHECK: {sequence}")



# In[1]:


#Next procedure
#This script checks both Quality score and deleted bases in a sequence 

with open("child.fastq", "r") as f:
# create variable with lines and use the .readlines() method to read the entire txt file    
    lines = f.readlines()     

print ("----- Running Genomic Quality Control -------")

# use loops to loop over each seq line. (4 lines)
for i in range(0, len(lines), 4):
    #now ill give each lines a variable according to what they represent
    header = lines[i].strip()  
    sequence = lines[i+1].strip()  
    plus = lines[i+2].strip()
    quality = lines[i+3].strip()
    #now ill use my "if " cond statement to check if the read contains bad machine quality scores
    if "!" in quality:
        print(f"QC DROPPED: {header} ")
    else :
        #else conditional statement to analyse the sequence structure for deletion(mutation)
        if "-" in sequence:
            print(f"MUTATION DETECTED:{sequence}(found in {header})")
        else:
            print(f"NORMAL READ: {sequence}" )


