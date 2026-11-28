
class Branch:

    def __init__(self, branch_id, branch_name, location):
       
        if isinstance(branch_id, bool) or not isinstance(branch_id, int) or branch_id <= 0:
            raise ValueError("Branch ID must be a positive integer.")

        if not isinstance(branch_name, str) or not branch_name.strip():
            raise ValueError("Branch name cannot be empty.")

        if not isinstance(location, str) or not location.strip():
            raise ValueError("Branch location cannot be empty.")

        self.__branch_id = branch_id
        self.__branch_name = branch_name.strip()
        self.__location = location.strip()
    
    @property
    def branch_id(self):
        return self.__branch_id

    @property
    def branch_name(self):
        return self.__branch_name

    @property
    def location(self):
        return self.__location

     