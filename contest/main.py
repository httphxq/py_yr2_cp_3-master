def array_diff(a, b):
    b_set = set(b)
    return [x for x in a if x not in b_set]


def sum_pairs(ints, s):
    seen = set()
    
    for num in ints:
        needed = s - num
        if needed in seen:
            return [needed, num]
        seen.add(num)
    
    return None


def remove_duplicate_ids(data):
    result = {}
    seen = set()
    
    for key in sorted(data.keys(), key=int, reverse=True):
        unique = []
        
        for char in data[key]:
            if char not in seen:
                if char not in unique:
                    unique.append(char)
        
        result[key] = unique
        seen.update(unique)
    
    return result


def lazy(n):
    def decorator(func):
        counter = {"count": 0}
        
        def wrapper(*args, **kwargs):
            counter["count"] += 1
            c = counter["count"]
            
            if n == -1:
                return None
            
            if n == 1:
                return func(*args, **kwargs)
            
            if n > 0:
                if (c - 1) % n == 0:
                    return func(*args, **kwargs)
                else:
                    return None
            
            if n < 0:
                k = abs(n)
                if c % k == 0:
                    return None
                else:
                    return func(*args, **kwargs)
        
        return wrapper
    return decorator 