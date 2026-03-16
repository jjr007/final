def encipher(input_str, shift_n):
    """Encrypt a message by shifting each letter down in the alphabet.

    Parameters
    ----------
    input_str : str
        The string to be encrypted using a Caesar cipher.
    shift_n : int
        The number of times the cipher should shift left or right in encryption.

    Returns
    -------
    output : str
        The encrypted message.

    """
    # transform input to lowercase / initialize reference and output lists
    alpha = 'abcdefghijklmnopqrstuvwxyz'
    output = ''
    input_str = input_str.lower()
    
    for char in input_str:

        # determine new character with shift / add to output string
        if char in alpha:
            new_index = (alpha.index(char) + shift_n) % 26  # determine new index number by adding shift_n
            output += alpha[new_index]
        else:
            output += char  # accounts for non-alphabetical characters

    return output


def decipher(encoded_str, shift_n):
    """Decipher an enciphered message.

    Parameters
    ----------
    encoded_str : str
        An already enciphered string to be deciphered using an inverse Cipher
    shift_n : int
        The original number used in enciphering, repurposed to revert the encryption.

    Returns
    -------
    output : str
        The deciphered message.

    """
    # transform input to lowercase / initialize reference alphabet and output list
    alpha = 'abcdefghijklmnopqrstuvwxyz'
    output = ''
    encoded_str = encoded_str.lower()
    
    for char in encoded_str:

        # determine new character with shift going backwards / add to output string
        if char in alpha:
            new_index = (alpha.index(char) - shift_n) % 26  # determine new index number by subtracting shift_n
            output += alpha[new_index]
        else:
            output += char  # accounts for non-alphabetical characters

    return output


def loc_keywds(enciphered_str, keywd, shift_n, report=False):
    """Determine the amount of times a keyword appears in an enciphered message.

    Parameters
    ----------
    enciphered_str : str
        The passage used to comb through for a specified keyword.
    keywd : str
        The word of interest, to be located within enciphered message.
    shift_n : int
        The original number used in enciphering.
    report : bool (optional), default False
        If True, indicates that output should be reported in a sentence.

    Returns
    -------
    num_keywds : int
        The number of times the specified keyword appears.
    statement : str
        Reports the number of keyword appearances using a sentence.
    
    """
    # encipher default strings to track number of appearances 
    temp_msg = encipher(keywd, shift_n)
    num_keywds = enciphered_str.count(temp_msg)

    # report the count amount in a sentence when report is marked True
    if (report == True) and num_keywds == 1:
        statement = "Your keyword appears in the enciphered message " + str(num_keywds) + " time."
        return statement
    elif (report == True):
        statement = "Your keyword appears in the enciphered message " + str(num_keywds) + " times."
        return statement
    
    return num_keywds