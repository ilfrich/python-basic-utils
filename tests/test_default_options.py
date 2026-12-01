from pbu.default_options import default_options, default_value


def test_default_options_basic_functionality():
    """Test basic functionality of default_options function"""
    defaults = {"a": 1, "b": 2}
    override = {"b": 4, "c": 3}
    
    result = default_options(default=defaults, override=override)
    expected = {"a": 1, "b": 4, "c": 3}
    
    assert result == expected


def test_default_options_with_allow_unknown_keys_false():
    """Test default_options with allow_unknown_keys=False"""
    defaults = {"a": 1, "b": 2}
    override = {"b": 4, "d": 5}
    
    result = default_options(default=defaults, override=override, allow_unknown_keys=False)
    expected = {"a": 1, "b": 4}
    
    assert result == expected


def test_default_options_with_none_override():
    """Test default_options when override is None"""
    defaults = {"a": 1, "b": 2}
    
    result = default_options(default=defaults, override=None)
    expected = defaults
    
    assert result == expected


def test_default_options_with_none_default():
    """Test default_options when default is None"""
    override = {"a": 1, "b": 2}
    
    result = default_options(default=None, override=override)
    expected = None
    
    assert result == expected


def test_default_options_both_none():
    """Test default_options when both default and override are None"""
    result = default_options(default=None, override=None)
    expected = None
    
    assert result == expected


def test_default_options_empty_dicts():
    """Test default_options with empty dictionaries"""
    result = default_options(default={}, override={})
    expected = {}
    
    assert result == expected


def test_default_options_only_defaults():
    """Test default_options with only defaults provided"""
    defaults = {"a": 1, "b": 2}
    
    result = default_options(default=defaults, override=None)
    expected = defaults
    
    assert result == expected


def test_default_options_override_overrides_defaults():
    """Test that override values replace default values"""
    defaults = {"a": 1, "b": 2, "c": 3}
    override = {"b": 20, "c": 30}
    
    result = default_options(default=defaults, override=override)
    expected = {"a": 1, "b": 20, "c": 30}
    
    assert result == expected


def test_default_options_empty_override():
    """Test default_options with empty override dict"""
    defaults = {"a": 1, "b": 2}
    override = {}
    
    result = default_options(default=defaults, override=override)
    expected = {"a": 1, "b": 2}
    
    assert result == expected


def test_default_options_mutation_protection():
    """Test that original dictionaries are not mutated"""
    defaults = {"a": 1, "b": 2}
    override = {"b": 4, "c": 3}
    
    # Store references to originals
    original_defaults = {"a": 1, "b": 2}
    original_override = {"b": 4, "c": 3}
    
    result = default_options(default=defaults, override=override)
    
    # Check that originals are unchanged
    assert defaults == original_defaults
    assert override == original_override
    
    # Check that result is correct
    expected = {"a": 1, "b": 4, "c": 3}
    assert result == expected


def test_default_value_with_none():
    """Test default_value function with None value"""
    result = default_value(value=None, fallback=5)
    assert result == 5


def test_default_value_with_disallowed_value():
    """Test default_value function with a disallowed value"""
    result = default_value(value=0, fallback=5, disallowed=[None, 0])
    assert result == 5


def test_default_value_with_allowed_value():
    """Test default_value function with an allowed value"""
    result = default_value(value=10, fallback=5)
    assert result == 10


def test_default_value_with_custom_disallowed_list():
    """Test default_value function with custom disallowed list"""
    result = default_value(value="test", fallback="fallback", disallowed=["test", "other"])
    assert result == "fallback"


def test_default_value_with_empty_disallowed_list():
    """Test default_value function with empty disallowed list"""
    result = default_value(value=None, fallback=5, disallowed=[])
    assert result == None


def test_default_value_with_default_disallowed():
    """Test default_value function with default disallowed list (None only)"""
    result = default_value(value="valid", fallback="fallback")
    assert result == "valid"
