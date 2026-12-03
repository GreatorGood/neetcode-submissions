class Solution:
    def checkValidString(self, s: str) -> bool:

        open_st = []
        star_st = []
        i = 0
        while i < len(s):
            if s[i] == "*" :
                star_st.append(i)

            elif s[i] == "(":
                open_st.append(i)

            else:
                if not open_st and not star_st:
                    return False
                if open_st:
                    open_st.pop()
                else:
                    star_st.pop()
                
            i += 1

        while open_st and star_st:
            if open_st[-1] > star_st[-1]:
                return False
            
            open_st.pop()
            star_st.pop()

        if open_st:
            return False
        
        return True
        

        