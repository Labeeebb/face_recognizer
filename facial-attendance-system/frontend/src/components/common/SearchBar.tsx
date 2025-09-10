import React, { useState } from 'react';

const SearchBar = ({ onSearch }) => {
    const [query, setQuery] = useState('');

    const handleInputChange = (event) => {
        setQuery(event.target.value);
    };

    const handleSearch = () => {
        onSearch(query);
    };

    return (
        <div className="flex items-center">
            <input
                type="text"
                value={query}
                onChange={handleInputChange}
                placeholder="Search..."
                className="border rounded p-2"
            />
            <button onClick={handleSearch} className="ml-2 bg-blue-500 text-white rounded p-2">
                Search
            </button>
        </div>
    );
};

export default SearchBar;