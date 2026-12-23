public class Remove {
    public static void main (String[] args) {
        
        String s1= "2-3 Years Dagestan and Forget";
        char target = 'e';
        
        //inbuilt method 
        
        String result = s1.replace(String.valueOf(target),"");
        System.out.println(result);
        System.out.println(remove(s1,target));
}

// without in built methods
private static String remove(String s1 ,char target) {
    
    StringBuilder result = new StringBuilder();
    
    
    for (int i=0;i<=s1.length()-1;i++) {
        
        if(s1.charAt(i)!=target) {
            result.append(s1.charAt(i));
        }
        
        
        
    }
    return result.toString();
}

 





}

// In this program we are removing a character from a string using both inbuilt methods 
// and without inbuilt methods