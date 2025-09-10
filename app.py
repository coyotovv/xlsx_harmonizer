import streamlit as st
import pandas as pd
from io import BytesIO

# --- Let's make this page look nice ---
st.set_page_config(
    page_title="Data Harmonizer",
    page_icon="⚙️",
    layout="wide"
)

# --- App Title and Intro ---
st.markdown("<h1>Data Harmonizer ⚙️</h1>", unsafe_allow_html=True)
st.markdown(
    """
    **Welcome to the Data Harmonizer!** 🚀
    This app helps you merge two Excel files based on a common key column. 
    It's like finding the right piston for a specific cylinder—everything has to fit just right!
    """
)
st.info("💡 **Instructions:** Upload your two Excel files below. We'll automatically merge them on the 'سند' column.")

# --- File Upload Section ---
st.markdown("---")
sales_col, purchase_col = st.columns(2)

with sales_col:
    st.subheader("Sales")
    sales_file = st.file_uploader("Upload your Sales file (.xlsx)", type="xlsx", key="sales_file")
    if sales_file:
        try:
            sales_df = pd.read_excel(sales_file)
            st.success("Sales file uploaded successfully!")
            st.dataframe(sales_df.head())
        except Exception as e:
            st.error(f"Error reading the sales file: {e}")
            sales_df = None

with purchase_col:
    st.subheader("Purchase")
    purchase_file = st.file_uploader("Upload your Purchase file (.xlsx)", type="xlsx", key="purchase_file")
    if purchase_file:
        try:
            purchase_df = pd.read_excel(purchase_file)
            st.success("Purchase file uploaded successfully!")
            st.dataframe(purchase_df.head())
        except Exception as e:
            st.error(f"Error reading the purchase file: {e}")
            purchase_df = None

# --- Main Logic: Harmonize and Analyze ---
if sales_file and purchase_file and 'sales_df' in locals() and 'purchase_df' in locals():
    st.markdown("---")
    
    if st.button("Harmonize Files"):
        try:
            st.markdown("### Harmonizing... ⏳")
            
            # Merging the two files using a hardcoded key and an inner join
            combined_df = pd.merge(sales_df, purchase_df, on='سند', how='inner', suffixes=('_x', '_y'))
            
            st.markdown("### Harmonization complete! ✅")
            st.write(f"{len(sales_df)} rows from the sales file and {len(purchase_df)} rows from the purchase file were merged. The final table has {len(combined_df)} rows.")

            # --- Picking which columns to show ---
            final_cols_to_show = ['تاریخ_x', 'سند', 'ورود_x', 'خالص_x', 'خالص_y', 'کاربر_x', 'فروشنده', 'سرگروه_x']
            
            # Let's check if our key columns exist
            found_cols = [col for col in final_cols_to_show if col in combined_df.columns]
            
            if not found_cols:
                st.warning("Couldn't find any of the columns we were looking for in the merged files.")
            else:
                final_data_to_show = combined_df[found_cols]
                
                # --- Filter and Display ---
                st.markdown("---")
                st.subheader("Filter and Display Data")
                st.dataframe(final_data_to_show, use_container_width=True)

                # --- Let's run the numbers! ---
                st.markdown("---")
                st.subheader("Summary of Results")
                
                total_sales = final_data_to_show['خالص_x'].sum() if 'خالص_x' in final_data_to_show.columns else 0
                total_purchase = final_data_to_show['خالص_y'].sum() if 'خالص_y' in final_data_to_show.columns else 0

                # Our profit calculations
                gross_profit_loss = total_sales - total_purchase
                
                # Custom purchase sum based on your formula
                purchase_sum_after_discount = (total_purchase / 0.9) * 0.85 if total_purchase > 0 else 0
                    
                net_profit_loss = total_sales - purchase_sum_after_discount
                
                # Displaying the results
                col_sum1, col_sum2, col_sum3, col_sum4, col_sum5 = st.columns(5)
                with col_sum1:
                    st.metric(label="Sales Sum", value=f"{total_sales:,.0f}")
                with col_sum2:
                    st.metric(label="Purchase Sum", value=f"{total_purchase:,.0f}")
                with col_sum3:
                    st.metric(label="Gross Profit/Loss", value=f"{gross_profit_loss:,.0f}")
                with col_sum4:
                    st.metric(label="Purchase Sum after Discount", value=f"{purchase_sum_after_discount:,.0f}")
                with col_sum5:
                    st.metric(label="Profit/Loss after Discount", value=f"{net_profit_loss:,.0f}")
                
                # --- Download Button ---
                output = BytesIO()
                final_data_to_show.to_excel(output, index=False)
                output.seek(0)
                
                st.download_button(
                    label="📥 Download Harmonized Data (.xlsx)",
                    data=output,
                    file_name="harmonized_data.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

        except Exception as e:
            st.error(f"Whoops! An error occurred during harmonization: {e}")

# --- Footer ---
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center;">
        <p>Made with ❤️ and a passion for data. 🛠️</p>
    </div>
    """,
    unsafe_allow_html=True
)
