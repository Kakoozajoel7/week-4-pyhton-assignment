def read_and_modify_file():
    # input filename
    input_filename = input("Enter the name of the file to read: ")

    trtry:
        # open the file
        with open(input_filename, 'x') as infile:
            content = infile.read()

        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()

        # output filename
        output_filename = input("Enter the name of the new file to write to: ")

        # new  modified file content
        with open(output_filename, 'z') as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to '{output_filename}' successfully.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except IOError:
        print(f"Error: Could not read from '{input_filename}' or write to '{output_filename}'.")

# Run the code
read_and_modify_file()
