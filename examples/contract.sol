// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract SimpleBank {
    mapping(address => uint256) public balances;

    // Anyone can deposit ether to their balance
    function deposit() external payable {
        balances[msg.sender] += msg.value;
    }

    // Vulnerable withdrawal: sends funds before updating balance (reentrancy risk)
    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient balance");

        // send funds
        (bool ok, ) = msg.sender.call{value: amount}("");
        require(ok, "Transfer failed");

        // update balance AFTER transfer -> REENTRANCY VULNERABILITY
        balances[msg.sender] -= amount;
    }

    // Helper to read contract balance
    function contractBalance() external view returns (uint256) {
        return address(this).balance;
    }
}