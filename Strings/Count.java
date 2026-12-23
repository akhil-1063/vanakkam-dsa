void main() {
    String s1 = "Doctor Doom";
     char tar = 'D';
    System.out.println(Count(s1,tar));
    
}

int Count(String s1 ,char target) {
    int counter =0;
    for(int i =0;i<=s1.length()-1;i++) {
        if(s1.charAt(i)==target) {
            counter++;
        }
    }
    return counter;
    
    
// This method counts the number of occurrences of a character in a string,and also the syntax i hv followed is based 
//upon the updated jdk 25